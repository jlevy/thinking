"""Adapt the series Soft Schema glossary record to the KPress definitions module.

``glossary.yaml`` stays the authored record, and its Soft Schema contract stays
host-owned. ``definition_set`` turns the record into a ``kpress.definitions``
``DefinitionSet`` that KPress checks and renders. The glossary page renders its
entries from ``::: glossary``. The tracked ``glossary.md`` twin expands the same
entries with ``DefinitionsModule.entry_markdown`` for reading on GitHub.
"""

from collections import defaultdict
from collections.abc import Mapping
from html import escape
from pathlib import Path
import re
from subprocess import run
from tempfile import TemporaryDirectory

from kpress.definitions import (
    SCHEMA_VERSION,
    Alternate,
    DefinitionEntry,
    DefinitionGroup,
    DefinitionSet,
    DefinitionsModule,
    SourceRef,
)
from ruamel.yaml import YAML

PAPER_USAGE = "*Paper usage.*"
TEACHING_LABEL = "See this in the explainer"
# The class lines KPress writes into generated entry Markdown, which GitHub shows as text.
ENTRY_ATTRIBUTES = re.compile(r"^\{\.kpress-term-[a-z]+\}\n", re.MULTILINE)
GENERATED_LINES = ("{.kpress-term-related}", "{.kpress-term-sources}", "{.kpress-term-teaching}")
TERM_LINK = re.compile(r"\]\(term:([a-z0-9-]+)\)")
ANGLE_DESTINATION = re.compile(r"\]\(<([^<>\s()]+)>\)")
# KPress escapes all punctuation in record labels. These escapes only add noise there.
LABEL_ESCAPE = re.compile(r"\\([,.():;/']|-(?! ))")


def read_glossary(source: Path) -> dict:
    """Read the canonical record with duplicate keys rejected."""
    return YAML(typ="safe").load(source.read_text(encoding="utf-8"))["glossary"]


def term_lines(source: Path) -> dict[str, int]:
    """Return the one-based line of each term record, for checker diagnostics."""
    terms = YAML().load(source.read_text(encoding="utf-8"))["glossary"]["terms"]
    return {key: terms.lc.key(key)[0] + 1 for key in terms}


def definition_set(
    glossary: Mapping,
    teaching: Mapping[str, tuple[str, str]],
    lines: Mapping[str, int] | None = None,
) -> DefinitionSet:
    """Turn the Soft Schema record into a KPress definition set.

    ``teaching`` maps each ``see_in_*`` field to the explainer page holding the section
    it names and the label of that backlink. A KPress entry has one teaching link, so a
    second backlink joins the detail.
    """
    sources = glossary["sources"]
    entries = []
    for key, record in glossary["terms"].items():
        alternates = [
            Alternate("abbreviation", text) for text in filter(None, [record.get("abbreviation")])
        ]
        alternates.extend(Alternate("alias", alias) for alias in record.get("aliases", ()))
        defined = record.get("defined_terms", ())
        detail = record.get("detail")
        if record["scope"] == "paper-specific":
            detail = f"{PAPER_USAGE} {detail}" if detail else PAPER_USAGE
        backlinks = [
            (f"{page}#{record[field]}", label)
            for field, (page, label) in teaching.items()
            if field in record
        ]
        for href, label in backlinks[1:]:
            detail = "\n\n".join(filter(None, (detail, f"[{label}]({href})")))
        if unknown := record["citations"].keys() - sources.keys():
            raise ValueError(f"{key}: unknown sources {', '.join(sorted(unknown))}")
        entries.append(
            DefinitionEntry(
                id=key,
                term=record["term"],
                short_definition=record["definition"],
                alternates=tuple(alternates),
                co_definitions=tuple(defined[1:]),
                defined_form=defined[0] if defined else None,
                sources=tuple(
                    SourceRef(sources[source]["label"], sources[source]["url"], locator)
                    for source, locator in record["citations"].items()
                ),
                detail=detail,
                related=tuple(record["related"]),
                teaching_href=backlinks[0][0] if backlinks else None,
                group=record["group"],
                location=f"glossary.yaml:{lines[key]}" if lines and key in lines else key,
            )
        )
    groups = tuple(DefinitionGroup(group, title) for group, title in glossary["groups"].items())
    return DefinitionSet(version=SCHEMA_VERSION, entries=tuple(entries), groups=groups)


def name_teaching_links(text: str, teaching: Mapping[str, tuple[str, str]]) -> str:
    """Name the paper each backlink leads to. KPress gives every entry one label."""
    generic = re.escape(TEACHING_LABEL)
    for page, label in teaching.values():
        stem = re.escape(page.removesuffix(".md"))
        text = re.sub(rf"\[{generic}\](?=\(<?{stem}\.md#)", f"[{label}]", text)
        text = re.sub(
            rf'(<a href="{stem}\.(?:md|html)#[^"]*"[^>]*>){generic}(?=</a>)',
            lambda match, label=label: match[1] + label,
            text,
        )
    return text


def format_glossary_markdown(source: str) -> str:
    with TemporaryDirectory(prefix="paper1-glossary-") as temp:
        path = Path(temp) / "glossary.md"
        path.write_text(source, encoding="utf-8")
        run(
            ["flowmark", "--auto", "--no-cache", str(path)],
            text=True,
            capture_output=True,
            check=True,
        )
        return path.read_text(encoding="utf-8")


def twin_entries(module: DefinitionsModule, teaching: Mapping[str, tuple[str, str]]) -> str:
    """Expand ``::: glossary`` into Markdown that GitHub renders with the same anchors."""
    by_group = defaultdict(list)
    for entry in module.definitions.entries:
        by_group[entry.group].append(entry)
    blocks = []
    for group in module.definitions.groups:
        blocks.append(f"## {group.title}")
        for entry in by_group[group.id]:
            _, *parts = module.entry_markdown(entry).strip().split("\n\n")
            anchor = escape(module.anchor(entry.id), quote=True)
            blocks.append(f'<h3 id="{anchor}">{escape(entry.term)}</h3>')
            for part in parts:
                if part.startswith(GENERATED_LINES):
                    part = TERM_LINK.sub(lambda match: f"](#{module.anchor(match[1])})", part)
                    part = LABEL_ESCAPE.sub(r"\1", ANGLE_DESTINATION.sub(r"](\1)", part))
                blocks.append(ENTRY_ATTRIBUTES.sub("", part))
    return name_teaching_links("\n\n".join(blocks), teaching)


def glossary_markdown(glossary: Mapping, entries: str) -> str:
    """Wrap the entries in the page's own introduction, index, and record notes."""
    terms = glossary["terms"]
    revision = glossary["paper_revision"]
    paper = (
        "https://github.com/what-social-construct/homotopical-encrypt"
        f"/blob/{revision}/papers/paper1/main.pdf"
    )
    protocol = paper.replace("/paper1/main.pdf", "/paper2/construction.pdf")
    blocks = [
        "<!-- Generated from glossary.yaml by build_reading_edition.py. -->",
        f"# {glossary['title']}",
        (
            "Look up a term as the series uses it. Each entry gives a short definition, "
            "source locators, and related concepts. Entries marked *Paper usage* describe "
            "this construction or its conventions."
        ),
        f"[Paper 1 manuscript]({paper}) · [Paper 2 manuscript]({protocol})",
        "## Start With the Decoding Problem",
        (
            "The ciphertext is a [cochain](#cochain). The sender’s model fixes a "
            "[Hodge projection](#hodge-projection). The [public classifier](#public-classifier) "
            "can assign one label to several models. Recovering the projection for the actual "
            "hidden model is the [Harmonic Cochain Problem](#harmonic-cochain-problem)."
        ),
        "## Find a Term",
        "<details>\n<summary>Alphabetical index</summary>",
    ]
    alphabetical = defaultdict(list)
    for key, entry in sorted(terms.items(), key=lambda item: item[1]["term"].casefold()):
        alphabetical[entry["term"][0].upper()].append(f"[{entry['term']}](#{key})")
    blocks.append(
        "\n".join(f"- **{letter}** " + " · ".join(items) for letter, items in alphabetical.items())
    )
    blocks.extend(
        (
            "</details>",
            entries,
            "## Structured Glossary",
            (
                f"Last source check {glossary['checked_on']}. The [records](glossary.yaml) "
                "and [schema](glossary.schema.json) define the term IDs and required citations."
            ),
            "<!-- This document follows common-doc-guidelines.md.\n"
            "See github.com/jlevy/practical-prose and review guidelines before editing.\n-->",
        )
    )
    return "\n\n".join(blocks) + "\n"
