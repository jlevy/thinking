#!/usr/bin/env python3
"""Build the local web bundle and print its article with KPress and Chromium.

Run with Python 3.12+ and ``kpress[pdf]==0.3.9`` installed. Use ``--chrome-channel
chrome`` to print with a local Google Chrome, or install Playwright Chromium and
omit that option. Serve the output with ``python -m http.server -d web`` to use
all of KPress's browser controls. Add ``--standalone`` for an offline HTML attachment.
"""

from __future__ import annotations

import argparse
import mimetypes
import re
import shutil
from dataclasses import replace
from functools import partial
from html import escape
from importlib.metadata import distribution, version
from importlib.resources import files
from pathlib import Path
from urllib.parse import unquote, urlsplit

from frontmatter_format import fmf_read
from kpress.format import DocumentInput, DocumentTree, RenderOptions, materialize_package_assets
from kpress.format import render_page
from playwright.sync_api import Route, sync_playwright

SOURCE = Path(__file__).resolve().parent
STYLE = SOURCE / "reading-edition.css"
EXPLAINER = "homotopical-encryption-paper1-explainer"
ORIGIN = "http://reading-edition.test"
KPRESS_VERSION = "0.3.9"
CAPTION = re.compile(
    r'(<figure\b[^>]*>)\s*(<img src="(figures/[^"<>]+)"[^>]*>)\s*</figure>\s*<p><em>'
    r"(Figure \d+\.)(?=\s)((?:(?!</em>).)+)</em>((?:(?!</p>).)*)</p>",
    re.S,
)
MARKDOWN_LINK = re.compile(rf'href="({EXPLAINER}|glossary|critical-review)\.md(?="|#)')
COMPANIONS = {
    "lean-crosswalk": "Lean Crosswalk",
    "recovery-demo": "One Ciphertext, Two Harmonic Lines",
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
REMOVE_WEB_LINKS = r"""() => {
  for (const link of document.querySelectorAll('article a[href]')) {
    if (link.origin !== location.origin || link.pathname === location.pathname) continue;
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
    html = CAPTION.sub(
        r'\1<a class="edition-figure-link" href="\3" title="Open the full-size figure">\2</a>'
        r'<figcaption class="kpress-figcaption"><strong>\4</strong>\5\6</figcaption></figure>',
        tree.html,
    )
    return replace(tree, html=web_links(html))


def reading_navigation(current: str, markdown_source: str) -> str:
    sections = (
        (f"{EXPLAINER}.html", "Explainer"),
        ("critical-review.html", "Review"),
        ("lean-crosswalk.html", "Lean crosswalk"),
        ("glossary.html", "Glossary"),
        ("recovery-demo.html", "Example"),
    )
    tabs = []
    for url, label in sections:
        flags = ' aria-current="page"' if url == current else ""
        tabs.append(f'<a href="{escape(url)}"{flags}>{escape(label)}</a>')
    return (
        '<div class="edition-toolbar"><nav class="edition-formats" aria-label="Publication formats">'
        f'<a href="{EXPLAINER}.pdf" aria-label="Explainer PDF">PDF</a>'
        f'<a href="{escape(markdown_source)}">Markdown</a></nav></div>'
        '<nav class="edition-tabs" aria-label="Reading views">' + "".join(tabs) + "</nav>"
    )


def companion_tree(source_text: str, title: str, tree: DocumentTree) -> DocumentTree:
    """Mount the authored interactive body inside the same KPress shell as the paper."""
    _, opening_tag, body_and_end = source_text.partition('<body class="edition-companion-source">')
    body, closing_tag, _ = body_and_end.partition("</body>")
    if not opening_tag or not closing_tag:
        raise ValueError(f"Expected a body in the source for {title}")
    return replace(tree, html=web_links(body))


def build_web(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    head_html = f"<style>{STYLE.read_text(encoding='utf-8')}</style>{BROWSER_HOST}"
    assets = None
    for stem, default_title in (
        (EXPLAINER, "How Homotopical Encryption Hides a Hodge Projection"),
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
            shutil.copyfile(source, output / source.name)
            markdown, frontmatter = fmf_read(source)
            markdown_source = source.name
            transform_tree = figure_captions
        frontmatter = frontmatter or {}
        page_name = f"{stem}.html"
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
                header_html=reading_navigation(page_name, markdown_source),
                head_extra_html=head_html,
                transform_tree=transform_tree,
            ),
        )
        if page.diagnostics:
            raise RuntimeError(f"KPress diagnostics in {source.name}: {page.diagnostics}")
        (output / page_name).write_text(page.html, encoding="utf-8")
        assets = page.assets if assets is None else assets.merged(page.assets)

    package = output / "_kpress"
    materialize_package_assets(assets, package)
    copy_licenses(package / "licenses")
    shutil.copytree(SOURCE / "figures", output / "figures", dirs_exist_ok=True)
    for name in ("contrast-icon.svg", "glossary.yaml", "glossary.schema.json"):
        shutil.copyfile(SOURCE / name, output / name)


def copy_licenses(destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    kpress = distribution("kpress")
    for entry in kpress.files or ():
        if entry.parent.name == "licenses" and entry.name in {"LICENSE", "NOTICE.md"}:
            destination_name = "NOTICE.txt" if entry.name == "NOTICE.md" else entry.name
            shutil.copyfile(kpress.locate_file(entry), destination / destination_name)
    licenses = files("kpress").joinpath("licenses")
    for name in ("github-slugger", "katex", "lucide", "pt-serif", "source-sans-3", "source-serif-4"):
        filename = f"{name}.txt"
        (destination / filename).write_bytes(licenses.joinpath(filename).read_bytes())
    (destination / "source.txt").write_text(
        f"KPress {KPRESS_VERSION} browser assets\n"
        f"Corresponding source: https://github.com/jlevy/kpress/tree/v{KPRESS_VERSION}\n",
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


def build_pdf(output: Path, channel: str | None) -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=channel)
        try:
            page = browser.new_page()
            page.route("**/*", lambda route: serve_asset(route, output))
            page.goto(f"{ORIGIN}/{EXPLAINER}.html", wait_until="networkidle")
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
            page.evaluate(REMOVE_WEB_LINKS)
            page.pdf(
                path=output / f"{EXPLAINER}.pdf",
                format="Letter",
                print_background=True,
                prefer_css_page_size=True,
                tagged=True,
                outline=True,
            )
        finally:
            browser.close()


def build_standalone(output: Path, channel: str | None) -> None:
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
            page.goto(f"{ORIGIN}/{EXPLAINER}.html", wait_until="load")
            page.wait_for_function(
                """() => {
                  const math = [...document.querySelectorAll('.kpress-math-render')];
                  return math.length && math.every(node => node.querySelector('.katex'));
                }"""
            )
            page.evaluate(REMOVE_WEB_LINKS)
            page.evaluate(export, licenses)
            (output / f"{EXPLAINER}-standalone.html").write_text(page.content(), encoding="utf-8")
        finally:
            browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=SOURCE / "web")
    parser.add_argument("--chrome-channel", choices=("chrome", "msedge"))
    parser.add_argument("--web-only", action="store_true")
    parser.add_argument("--standalone", action="store_true", help="also write a one-file HTML reading copy")
    args = parser.parse_args()
    if version("kpress") != KPRESS_VERSION:
        parser.error(f"Build with kpress[pdf]=={KPRESS_VERSION}.")
    output = args.output.resolve()
    build_web(output)
    if not args.web_only:
        build_pdf(output, args.chrome_channel)
    if args.standalone:
        build_standalone(output, args.chrome_channel)
    print(output)


if __name__ == "__main__":
    main()
