"""Render the reader glossary from the Paper 1 Soft Schema record."""

from collections import defaultdict
from html import escape
from pathlib import Path

from ruamel.yaml import YAML


def read_glossary(source: Path) -> dict:
    """Read the canonical record with duplicate keys rejected."""
    return YAML(typ="safe").load(source.read_text(encoding="utf-8"))["glossary"]


def glossary_markdown(glossary: dict, explainer: str) -> str:
    terms, groups, sources = (glossary[field] for field in ("terms", "groups", "sources"))
    revision = glossary["paper_revision"]
    paper = (
        "https://github.com/what-social-construct/homotopical-encrypt"
        f"/blob/{revision}/papers/paper1/main.pdf"
    )
    blocks = [
        "<!-- Generated from glossary.yaml by build_reading_edition.py. -->",
        f"# {glossary['title']}",
        (
            "Look up a term as the paper uses it. Each entry gives a short definition, "
            "source locators, and related concepts. Entries marked *Paper usage* describe "
            "this construction or its conventions."
        ),
        f"[Explainer]({explainer}.md) · [Paper 1, revision `{revision[:8]}`]({paper})",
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
                blocks.append(f"[See this in the explainer]({explainer}.md#{section}).")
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
