#!/usr/bin/env python3
"""Build the local web bundle and print both articles with KPress and Chromium.

Use the pinned KPress submodule and its locked environment. See design-system.md
for the build command. Add ``--standalone`` for an offline HTML attachment.
"""

from __future__ import annotations

import argparse
import mimetypes
import re
import shutil
from collections.abc import Mapping
from dataclasses import replace
from functools import partial
from html import escape
from importlib.metadata import version
from importlib.resources import files
from pathlib import Path
from subprocess import CalledProcessError, check_output, run
from urllib.parse import unquote, urlsplit

import kpress
from frontmatter_format import fmf_read
from kpress.definitions import DefinitionsModule, check_definitions
from kpress.devices import DEFAULT_DEVICE_KINDS, DevicesModule, device_markdown
from kpress.format import (
    DocumentInput,
    DocumentTree,
    RenderOptions,
    materialize_package_assets,
)
from kpress.format import render_page
from markdown_it import MarkdownIt
from playwright.sync_api import Route, sync_playwright

from build_glossary import (
    TEACHING_LABEL,
    definition_set,
    format_glossary_markdown,
    glossary_markdown,
    name_teaching_links,
    read_glossary,
    term_lines,
    twin_entries,
)

SOURCE = Path(__file__).resolve().parent
KPRESS = SOURCE.parents[1] / "vendor" / "kpress"
STYLE = SOURCE / "reading-edition.css"
EXPLAINER = "homotopical-encryption-paper1-explainer"
PAPER2 = "homotopical-encryption-paper2-explainer"
PAPERS = (EXPLAINER, PAPER2)
READING_VIEWS = {
    EXPLAINER: ("critical-review", "lean-crosswalk"),
    PAPER2: ("paper2-critical-review", "paper2-lean-crosswalk"),
}
ORIGIN = "http://reading-edition.test"
PUBLISHED_EDITION = "https://jlevy.github.io/thinking/explorations/"
# The glossary backlink fields, the explainers they lead to, and the backlink labels.
TEACHING = {
    "see_in_paper": (f"{EXPLAINER}.md", "See this in Paper 1’s explainer"),
    "see_in_paper2": (f"{PAPER2}.md", "See this in Paper 2’s explainer"),
}
PREVIEW_TERMS = {
    EXPLAINER: frozenset(
        {
            "cochain",
            "cohomology",
            "harmonic-cochain-problem",
            "hodge-projection",
            "public-classifier",
        }
    ),
    PAPER2: frozenset(
        {"two-slot-manifest", "scoped-delivery-token", "proof-subject", "release-simulation"}
    ),
}
GLOSSARY_LINK = re.compile(r"\]\(glossary\.md#([a-z0-9-]+)\)")
# A blockquote whose bold run-in label names its role: "> **Worked example. Title.** Body".
LABELED_QUOTE = re.compile(
    r"\*\*(Worked example|Notation|What this shows|Pitfall)\.(?:\s+([^*\n]+?))?\*\*\s+"
)
DEVICE_ROLES = {
    "Worked example": "worked-example",
    "Notation": "notation",
    "What this shows": "key-point",
    "Pitfall": "pitfall",
}
# One restrained treatment for every role. The label carries the distinction.
DEVICES = DevicesModule(
    kinds=tuple(
        replace(
            kind,
            tone="neutral",
            label="What this shows" if kind.id == "key-point" else kind.label,
        )
        for kind in DEFAULT_DEVICE_KINDS
        if kind.id in DEVICE_ROLES.values()
    )
)
CAPTION = re.compile(
    r'(<figure\b[^>]*>)\s*(<img src="(figures/[^"<>]+)"[^>]*>)\s*</figure>\s*<p><em>'
    r"(Figure \d+\.)(?=\s)((?:(?!</em>).)+)</em>((?:(?!</p>).)*)</p>",
    re.S,
)
READING_SOURCES = (
    *PAPERS, "glossary", *READING_VIEWS[EXPLAINER], *READING_VIEWS[PAPER2]
)
MARKDOWN_LINK = re.compile(
    rf'href="({"|".join(map(re.escape, READING_SOURCES))})\.md(?="|#)'
)
COMPANIONS = {
    "lean-crosswalk": "Lean Crosswalk",
}
BROWSER_HOST = """<script>
if (location.protocol === 'file:') {
  document.documentElement.dataset.editionFile = 'true';
}
document.addEventListener('DOMContentLoaded', () => {
  const viewport = document.querySelector('[data-kpress-viewport]');
  const toolbar = viewport?.querySelector('.edition-toolbar');
  const settings = document.querySelector('[data-kpress-widget="settings"]');
  if (toolbar && settings) toolbar.append(settings);

  const toggle = viewport?.querySelector('[data-kpress-toc-toggle]');
  const toc = viewport?.querySelector('[data-kpress-toc]');
  if (location.protocol === 'file:' || !toggle || !toc) return;

  // Use KPress's own toggle so its backdrop, ARIA state, and scroll lock agree.
  const drawerOpen = () => toggle.getAttribute('aria-expanded') === 'true';
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || event.defaultPrevented || !drawerOpen()) return;
    event.preventDefault();
    toggle.click();
    toggle.focus({preventScroll: true});
  });
  document.addEventListener('focusin', event => {
    if (drawerOpen() && !toggle.contains(event.target) && !toc.contains(event.target)) {
      toggle.click();
    }
  });
  new ResizeObserver(() => {
    if (drawerOpen() && !toggle.getClientRects().length) toggle.click();
  }).observe(viewport);
});
</script>"""
PRINT_READERS = {
    "publishedEdition": PUBLISHED_EDITION,
    "readingPaths": [f"/{stem}.html" for stem in READING_SOURCES],
}
PORTABLE_EDITION_LINKS = r"""({publishedEdition, readingPaths}) => {
  for (const link of document.querySelectorAll('article a[href]')) {
    if (link.origin !== location.origin || link.pathname === location.pathname) continue;
    if (readingPaths.includes(link.pathname)) {
      link.href = new URL(link.pathname.slice(1) + link.search + link.hash, publishedEdition).href;
      continue;
    }
    if (link.matches('.edition-figure-link')) {
      link.removeAttribute('href');
      continue;
    }
    const previous = link.previousSibling;
    const next = link.nextSibling;
    if (next?.nodeType === Node.TEXT_NODE && /^\s*·/.test(next.data)) {
      next.data = next.data.replace(/^\s*·/, '');
    } else if (previous?.nodeType === Node.TEXT_NODE) {
      previous.data = previous.data.replace(/·\s*$/, '');
    }
    link.remove();
  }
}"""


def web_links(html: str) -> str:
    return MARKDOWN_LINK.sub(r'href="\1.html', html)


def figure_captions(tree: DocumentTree) -> DocumentTree:
    """Keep the Markdown-readable captions attached to their images in both editions."""
    def figure(match: re.Match[str]) -> str:
        tag, image, path, number, caption, tail = match.groups()
        demo = ""
        if path == "figures/hidden-lines.svg":
            tag = tag[:-1] + ' id="one-bit-example">'
            demo = (SOURCE / "recovery-demo.html").read_text(encoding="utf-8")
        return (
            f'{tag}<a class="edition-figure-link" href="{path}" title="Open the full-size figure">'
            f'{image}</a>{demo}<figcaption class="kpress-figcaption"><strong>{number}</strong>'
            f'{caption}{tail}</figcaption></figure>'
        )

    html = CAPTION.sub(figure, tree.html)
    return replace(tree, html=web_links(html))


def glossary_page(tree: DocumentTree) -> DocumentTree:
    tree = figure_captions(tree)
    return replace(tree, html=name_teaching_links(tree.html, TEACHING))


def checked_glossary(source: Path) -> tuple[dict, DefinitionsModule]:
    """Read the record and return it with a KPress module for its checked definitions."""
    glossary = read_glossary(source)
    definitions = definition_set(glossary, TEACHING, term_lines(source))
    if diagnostics := check_definitions(definitions):
        raise ValueError(
            "\n".join(
                f"{item.location}: {item.code} at {item.field}: {item.message}"
                for item in diagnostics
            )
        )
    module = DefinitionsModule(
        definitions,
        glossary_href="glossary.html",
        anchor_prefix="",
        related_label="See also",
        teaching_label=TEACHING_LABEL,
    )
    return glossary, module


def term_links(markdown: str, terms: Mapping) -> str:
    """Point the explainers' GitHub-readable glossary links at KPress term records."""
    def link(match: re.Match[str]) -> str:
        if match[1] not in terms:
            raise ValueError(f"Missing glossary entry: {match[1]}")
        return f"](term:{match[1]})"

    return GLOSSARY_LINK.sub(link, markdown)


def labeled_devices(markdown: str) -> str:
    """Render the labeled blockquotes of the tracked Markdown as KPress devices.

    The label stays in the device title: KPress shows a title in place of the label.
    """
    lines = re.split(r"(?<=\n)", markdown)
    quotes = [
        token.map
        for token in MarkdownIt("commonmark").parse(markdown)
        if token.type == "blockquote_open" and token.level == 0 and token.map
    ]
    for start, end in reversed(quotes):
        quote = "".join(re.sub(r"^ {0,3}> ?", "", line) for line in lines[start:end])
        if match := LABELED_QUOTE.match(quote):
            label, title = match[1], match[2]
            title = f"{label}. {title.removesuffix('.')}" if title else None
            body = quote[match.end():]
            lines[start:end] = [device_markdown(DEVICE_ROLES[label], body, title=title)]
    return "".join(lines)


def reading_navigation(stem: str, markdown_source: str) -> str:
    paper = PAPER2 if stem in (PAPER2, *READING_VIEWS[PAPER2]) else EXPLAINER
    pdf = f'<a href="{paper}.pdf" aria-label="Explainer PDF">PDF</a>'
    toolbar = (
        '<div class="edition-toolbar"><nav class="edition-formats" aria-label="Publication formats">'
        f'{pdf}<a href="{escape(markdown_source)}">Markdown</a></nav></div>'
    )
    paper_links = []
    for index, destination in enumerate(PAPERS, 1):
        if destination == paper and stem != "glossary":
            paper_links.append(f'<span aria-current="location">Paper {index}</span>')
        else:
            paper_links.append(f'<a href="{destination}.html">Paper {index}</a>')
    review, crosswalk = READING_VIEWS[paper]
    sections = (
        (paper, "Explainer"),
        (review, "Review"),
        (crosswalk, "Lean crosswalk"),
        ("glossary", "Glossary"),
    )
    tabs = []
    for destination, label in sections:
        flags = ' aria-current="page"' if destination == stem else ""
        tabs.append(f'<a href="{destination}.html"{flags}>{label}</a>')
    return (
        toolbar
        + '<nav class="edition-papers" aria-label="Papers">' + "".join(paper_links) + "</nav>"
        + '<nav class="edition-tabs" aria-label="Reading views">' + "".join(tabs) + "</nav>"
    )


def companion_tree(source_text: str, title: str, tree: DocumentTree) -> DocumentTree:
    """Mount the authored interactive body inside the same KPress shell as the paper."""
    _, opening_tag, body_and_end = source_text.partition('<body class="edition-companion-source">')
    body, closing_tag, _ = body_and_end.partition("</body>")
    if not opening_tag or not closing_tag:
        raise ValueError(f"Expected a body in the source for {title}")
    return replace(tree, html=web_links(body))


def build_web(output: Path, *, previews: bool = False, write_glossary: bool = False) -> None:
    output.mkdir(parents=True, exist_ok=True)
    head_html = f"<style>{STYLE.read_text(encoding='utf-8')}</style>{BROWSER_HOST}"
    glossary, definitions = checked_glossary(SOURCE / "glossary.yaml")
    if write_glossary:
        twin = glossary_markdown(glossary, twin_entries(definitions, TEACHING))
        (SOURCE / "glossary.md").write_text(format_glossary_markdown(twin), encoding="utf-8")
    assets = None
    for stem, default_title in (
        (EXPLAINER, "How Homotopical Encryption Hides a Hodge Projection"),
        (PAPER2, "How a Ledger Transfer Stays Bound to Its Ciphertext"),
        ("paper2-critical-review", "Critical Review of Homotopical Encryption Paper 2"),
        ("paper2-lean-crosswalk", "Paper 2 Lean Crosswalk"),
        ("glossary", "Glossary for Homotopical Encryption"),
        ("critical-review", "Critical Review of Homotopical Encryption Paper 1"),
        *COMPANIONS.items(),
    ):
        is_companion = stem in COMPANIONS
        source = SOURCE / f"{stem}.{'html' if is_companion else 'md'}"
        source_text = source.read_text(encoding="utf-8")
        if is_companion:
            markdown, frontmatter = f"# {default_title}", {}
            markdown_source = f"{EXPLAINER}.md"
            transform_tree = partial(companion_tree, source_text, default_title)
        else:
            (output / source.name).write_text(source_text, encoding="utf-8")
            if stem == "glossary":
                markdown, frontmatter = glossary_markdown(glossary, "::: glossary\n:::"), {}
                transform_tree = glossary_page
            else:
                markdown, frontmatter = fmf_read(source)
                markdown = labeled_devices(term_links(markdown, glossary["terms"]))
                transform_tree = figure_captions
            markdown_source = source.name
        preview_ids = PREVIEW_TERMS.get(stem) if previews else None
        terms = replace(definitions, previews=bool(preview_ids), preview_ids=preview_ids)
        frontmatter = frontmatter or {}
        page_name = f"{stem}.html"
        page_head = head_html
        if stem == PAPER2:
            page_head += '<style>:root { --kpress-print-footer: "Homotopical Encryption · Paper 2 Explainer"; }</style>'
        page = render_page(
            DocumentInput(
                title=str(frontmatter.get("title") or default_title),
                source_text=source_text,
                source_path=source.name,
                logical_path=page_name,
                body_markdown=markdown,
                frontmatter=frontmatter,
            ),
            RenderOptions(
                asset_mode="hashed",
                asset_url_prefix="./_kpress/",
                mono_font="system",
                include_toc="off" if is_companion else "on",
                toc_collapse_depth=1,
                show_frontmatter=False,
                content_card=False,
                widgets={"settings": {"choosers": ["theme", "reading-font"]}},
                header_html=reading_navigation(stem, markdown_source),
                head_extra_html=page_head,
                transform_tree=transform_tree,
                modules=(DEVICES, terms),
            ),
        )
        if page.diagnostics:
            raise RuntimeError(f"KPress diagnostics in {source.name}: {page.diagnostics}")
        html = page.html
        if re.search(r"</(?:blockquote|div|aside)>\s*<figure\b", html):
            html = html.replace(
                "</head>",
                '<style media="print">.kpress-prose > :is(blockquote, .kpress-device)'
                ":has(+ figure) { break-after: avoid; }</style>\n</head>",
                1,
            )
        (output / page_name).write_text(html, encoding="utf-8")
        assets = page.assets if assets is None else assets.merged(page.assets)

    glossary_html = (output / "glossary.html").read_text(encoding="utf-8")
    glossary_targets = set()
    for paper, field in zip(PAPERS, ("see_in_paper", "see_in_paper2"), strict=True):
        article_html = (output / f"{paper}.html").read_text(encoding="utf-8")
        glossary_targets.update(re.findall(r'href="glossary\.html#([^"]+)"', article_html))
        explainer_targets = set(re.findall(r'<h[2-4]\b[^>]*\bid="([^"]+)"', article_html))
        for term in glossary["terms"].values():
            if (section := term.get(field)) and section not in explainer_targets:
                raise ValueError(f"Missing explainer section for {term['term']}: {section}")
    entries = re.findall(
        r'<section class="kpress-term" data-kpress-term="([^"]+)">\s*<h3\b[^>]*\bid="([^"]+)"',
        glossary_html,
    )
    if sorted(anchor for key, anchor in entries if key == anchor) != sorted(glossary["terms"]):
        raise ValueError("Rendered glossary entries do not carry the authored term IDs")
    if missing := glossary_targets - glossary["terms"].keys():
        raise ValueError(f"Missing glossary entries: {', '.join(sorted(missing))}")

    example_url = f"{EXPLAINER}.html#one-bit-example"
    (output / "recovery-demo.html").write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<meta http-equiv="refresh" content="0; url={example_url}">'
        '<title>One-bit recovery example</title></head><body>'
        f'<p><a href="{example_url}">Open the one-bit recovery example in the explainer</a>.</p>'
        '</body></html>\n',
        encoding="utf-8",
    )

    package = output / "_kpress"
    materialize_package_assets(assets, package)
    copy_licenses(package / "licenses")
    shutil.copytree(SOURCE / "figures", output / "figures", dirs_exist_ok=True)
    for name in ("contrast-icon.svg", "glossary.yaml", "glossary.schema.json"):
        shutil.copyfile(SOURCE / name, output / name)


def copy_licenses(destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(KPRESS / "LICENSE", destination / "LICENSE")
    shutil.copyfile(KPRESS / "NOTICE.md", destination / "NOTICE.txt")
    licenses = files("kpress").joinpath("licenses")
    for name in ("github-slugger", "katex", "lucide", "pt-serif", "source-sans-3", "source-serif-4"):
        filename = f"{name}.txt"
        (destination / filename).write_bytes(licenses.joinpath(filename).read_bytes())
    commit = check_output(["git", "-C", str(KPRESS), "rev-parse", "HEAD"], text=True).strip()
    (destination / "source.txt").write_text(
        f"KPress {version('kpress')} browser assets\n"
        f"Corresponding source: https://github.com/jlevy/kpress/tree/{commit}\n",
        encoding="utf-8",
    )


def serve_asset(route: Route, root: Path) -> None:
    """Resolve local publication assets without a live server or a network request."""
    url = urlsplit(route.request.url)
    path = (root / unquote(url.path).lstrip("/")).resolve()
    if f"{url.scheme}://{url.netloc}" != ORIGIN or not path.is_relative_to(root):
        route.abort()
    elif not path.is_file():
        route.fulfill(status=404)
    else:
        media_type = mimetypes.guess_type(path)[0] or "application/octet-stream"
        route.fulfill(path=path, content_type=media_type)


def build_pdf(output: Path, channel: str | None, stem: str = EXPLAINER) -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=channel)
        try:
            page = browser.new_page()
            page.route("**/*", lambda route: serve_asset(route, output))
            page.goto(f"{ORIGIN}/{stem}.html", wait_until="networkidle")
            page.emulate_media(media="print")
            page.evaluate(
                """async () => {
                  document.documentElement.getBoundingClientRect();
                  const style = getComputedStyle(document.documentElement);
                  const sans = style.getPropertyValue('--kpress-font-sans').trim();
                  const prose = style.getPropertyValue('--kpress-font-prose').trim();
                  await Promise.all([sans, prose].filter(Boolean).map(
                    family => document.fonts.load(`400 1rem ${family}`, 'Aa 0123')));
                  await document.fonts.ready;
                  const figures = [...document.querySelectorAll('article img')];
                  for (const image of figures) image.loading = 'eager';
                  await Promise.all(figures.map(image => image.decode()));
                }"""
            )
            page.evaluate(PORTABLE_EDITION_LINKS, PRINT_READERS)
            page.pdf(
                path=output / f"{stem}.pdf",
                format="Letter",
                print_background=True,
                prefer_css_page_size=True,
                tagged=True,
                outline=True,
            )
        finally:
            browser.close()


def build_standalone(output: Path, channel: str | None, stem: str = EXPLAINER) -> None:
    """Capture KPress's rendered math and embed every resource used by the reading copy."""
    export = (SOURCE / "standalone-reader.js").read_text(encoding="utf-8")
    licenses = "\n\n".join(
        f"{path.name}\n\n{path.read_text(encoding='utf-8')}"
        for path in sorted((output / "_kpress" / "licenses").iterdir())
    )
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=channel)
        try:
            page = browser.new_page(color_scheme="light")
            page.route("**/*", lambda route: serve_asset(route, output))
            page.goto(f"{ORIGIN}/{stem}.html", wait_until="load")
            page.wait_for_function(
                """() => {
                  const math = [...document.querySelectorAll('.kpress-math-render')];
                  return math.length && math.every(node => node.querySelector('.katex'));
                }"""
            )
            page.evaluate(PORTABLE_EDITION_LINKS, PRINT_READERS)
            page.evaluate(export, licenses)
            markup = re.sub(r"(?m)^[ \t]+$", "", page.content())
            (output / f"{stem}-standalone.html").write_text(markup, encoding="utf-8")
        finally:
            browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=SOURCE / "web")
    parser.add_argument("--chrome-channel", choices=("chrome", "msedge"))
    parser.add_argument("--web-only", action="store_true")
    parser.add_argument(
        "--standalone",
        action="store_true",
        help="also write a one-file HTML reading copy",
    )
    parser.add_argument(
        "--definition-previews",
        action="store_true",
        help="enable the contextual glossary previews",
    )
    parser.add_argument(
        "--write-glossary",
        action="store_true",
        help="refresh the checked-in glossary Markdown",
    )
    parser.add_argument(
        "--check-glossary",
        action="store_true",
        help="check the Soft Schema, KPress definitions, and generated Markdown without rendering",
    )
    args = parser.parse_args()
    if args.check_glossary:
        source = SOURCE / "glossary.yaml"
        try:
            run(
                ["softschema", "validate", str(source), "--require", "structural"],
                text=True,
                capture_output=True,
                check=True,
            )
            glossary, definitions = checked_glossary(source)
            expected = format_glossary_markdown(
                glossary_markdown(glossary, twin_entries(definitions, TEACHING))
            )
        except ValueError as error:
            parser.error(str(error))
        except CalledProcessError as error:
            detail = (error.stderr or error.stdout or "").strip()
            parser.error(detail or f"{error.cmd[0]} failed")
        except FileNotFoundError as error:
            parser.error(f"Install {error.filename} to check the glossary")
        if (SOURCE / "glossary.md").read_text(encoding="utf-8") != expected:
            parser.error("Glossary Markdown is stale. Rebuild with --write-glossary.")
        print("Glossary schema, KPress definition checks, and Markdown match.")
        return
    if not Path(kpress.__file__).resolve().is_relative_to(KPRESS / "src"):
        parser.error("Run the build with the editable KPress submodule. See design-system.md.")
    output = args.output.resolve()
    build_web(output, previews=args.definition_previews, write_glossary=args.write_glossary)
    for stem in PAPERS:
        if not args.web_only:
            build_pdf(output, args.chrome_channel, stem)
        if args.standalone:
            build_standalone(output, args.chrome_channel, stem)
    print(output)


if __name__ == "__main__":
    main()
