"""Render the reader glossary from the series Soft Schema record."""

from collections import defaultdict
from html import escape
from pathlib import Path
import re
from subprocess import run
from tempfile import TemporaryDirectory

from markdown_it import MarkdownIt
from ruamel.yaml import YAML


def read_glossary(source: Path) -> dict:
    """Read the canonical record with duplicate keys rejected."""
    return YAML(typ="safe").load(source.read_text(encoding="utf-8"))["glossary"]


def check_definition_style(terms: dict) -> None:
    """Check defining emphasis independently of the glossary layout."""
    markdown = MarkdownIt()
    for key, entry in terms.items():
        expected = list(entry.get("defined_terms", [entry["term"]]))
        alternates = [*entry.get("aliases", ())]
        if abbreviation := entry.get("abbreviation"):
            alternates.insert(0, abbreviation)
        if alternates:
            label = " or ".join(alternates)
            if len(alternates) == 1 and not abbreviation:
                label = "or " + label
            expected[0] += f" ({label})"
        definition = entry["definition"]
        tokens = markdown.parseInline(definition)[0].children or []
        strong_terms = []
        for index, token in enumerate(tokens):
            if token.type == "strong_open":
                value, end = tokens[index + 1 : index + 3]
                if token.markup != "**" or value.type != "text" or end.type != "strong_close":
                    raise ValueError(f"{key}: use plain text inside each bold term")
                strong_terms.append(value.content)
        if [term.casefold() for term in strong_terms] != [
            term.casefold() for term in expected
        ] or definition.count("**") != 2 * len(expected):
            wanted = ", ".join(f"**{term}**" for term in expected)
            raise ValueError(
                f"{key}: bold only the defined terms and their declared alternates: {wanted}"
            )
        for field in ("definition", "detail"):
            content = entry.get(field, "")
            raw_bold = re.search(r"<(?:b|strong)\b", content, re.IGNORECASE)
            detail_bold = field == "detail" and any(
                token.type == "strong_open"
                for token in markdown.parseInline(content)[0].children or []
            )
            if raw_bold or detail_bold:
                raise ValueError(f"{key}: reserve bold for terms in the definition sentence")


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


def glossary_markdown(glossary: dict, explainer: str, paper2: str) -> str:
    terms, groups, sources = (glossary[field] for field in ("terms", "groups", "sources"))
    check_definition_style(terms)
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
    blocks.append("</details>")

    by_group = defaultdict(list)
    for key, entry in terms.items():
        by_group[entry["group"]].append((key, entry))
    unknown_groups = by_group.keys() - groups.keys()
    if unknown_groups:
        raise ValueError(f"Unknown glossary groups: {', '.join(sorted(unknown_groups))}")
    for group, title in groups.items():
        blocks.append(f"## {title}")
        for key, entry in by_group[group]:
            blocks.extend(
                (
                    f'<h3 id="{escape(key, quote=True)}">{escape(entry["term"])}</h3>',
                    entry["definition"],
                )
            )
            if detail := entry.get("detail"):
                blocks.append(detail)
            related = ", ".join(
                f"[{terms[target]['term']}](#{target})" for target in entry["related"]
            )
            blocks.append(f"See {related}.")
            if section := entry.get("see_in_paper"):
                blocks.append(f"[See this in Paper 1's explainer]({explainer}.md#{section}).")
            if section := entry.get("see_in_paper2"):
                blocks.append(f"[See this in Paper 2's explainer]({paper2}.md#{section}).")
            citations = ",\n".join(
                f"[{sources[source]['label']}, {locator}]({sources[source]['url']})"
                for source, locator in entry["citations"].items()
            )
            if entry["scope"] == "paper-specific":
                citations = f"*Paper usage.*\n{citations}"
            blocks.append(f"{citations}.")

    blocks.extend(
        (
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
