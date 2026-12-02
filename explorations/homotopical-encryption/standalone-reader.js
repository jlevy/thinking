// Run during export against the rendered KPress page. The attachment has no scripts.
async (licenses) => {
  const resources = new Map();
  async function readResource(url) {
    const response = await fetch(url);
    if (!response.ok) throw new Error("Cannot embed " + url);
    return response;
  }

  function dataURL(reference, base) {
    if (reference.startsWith("data:") || reference.startsWith("#")) {
      return Promise.resolve(reference);
    }
    const url = new URL(reference, base);
    if (url.origin !== location.origin) throw new Error("External reading asset: " + url);
    if (!resources.has(url.href)) {
      resources.set(url.href, (async () => {
        const blob = await (await readResource(url)).blob();
        return new Promise((resolve, reject) => {
          const reader = new FileReader();
          reader.addEventListener("load", () => resolve(reader.result), {once: true});
          reader.addEventListener("error", () => reject(reader.error), {once: true});
          reader.readAsDataURL(blob);
        });
      })());
    }
    return resources.get(url.href);
  }

  async function inlineCSS(css, base) {
    const pattern = /url\(\s*(?:"([^"]*)"|'([^']*)'|([^)]+))\s*\)/g;
    const matches = [...css.matchAll(pattern)];
    const urls = await Promise.all(
      matches.map(([, double, single, bare]) => dataURL((double ?? single ?? bare).trim(), base)),
    );
    let position = 0;
    return css.replace(pattern, () => 'url("' + urls[position++] + '")');
  }

  document.getElementById("edition-definition-preview")?.remove();
  document.querySelector('link[href="./definition-previews.css"]')?.remove();
  for (const term of document.querySelectorAll("[data-edition-definition]")) {
    for (const attribute of ["data-edition-definition", "data-edition-term", "aria-controls", "aria-expanded"]) {
      term.removeAttribute(attribute);
    }
  }

  document.querySelector("#one-bit-example .recovery-demo")?.remove();
  document.getElementById("one-bit-example")?.removeAttribute("data-recovery-active");

  const styles = [...document.querySelectorAll('link[rel="stylesheet"], style')];
  await Promise.all(styles.map(async node => {
    if (node.tagName === "STYLE") {
      node.textContent = await inlineCSS(node.textContent, location.href);
      return;
    }
    const css = await (await readResource(node.href)).text();
    const style = document.createElement("style");
    style.textContent = await inlineCSS(css, node.href);
    node.replaceWith(style);
  }));

  await Promise.all([...document.querySelectorAll("article img")].map(async image => {
    image.loading = "eager";
    image.src = await dataURL(image.getAttribute("src"), location.href);
    await image.decode();
  }));

  const contents = document.createElement("details");
  contents.className = "portable-contents";
  const summary = contents.appendChild(document.createElement("summary"));
  summary.textContent = "Contents";
  const nav = contents.appendChild(document.createElement("nav"));
  nav.setAttribute("aria-label", "Table of contents");
  const lists = [nav.appendChild(document.createElement("ul"))];
  for (const entry of document.querySelectorAll("[data-kpress-toc] li")) {
    const level = Number(entry.className.match(/\btoc-h(\d+)\b/)[1]);
    lists.length = Math.min(lists.length, level);
    while (lists.length < level) {
      lists.push(lists.at(-1).lastElementChild.appendChild(document.createElement("ul")));
    }
    const source = entry.querySelector("a");
    const link = lists.at(-1).appendChild(document.createElement("li"))
      .appendChild(document.createElement("a"));
    link.setAttribute("href", source.getAttribute("href"));
    link.textContent = source.textContent;
  }
  document.querySelector(".kpress-prose > .edition-front").after(contents);

  for (const node of document.querySelectorAll(
    "script, .kpress-site-header, [data-kpress-widget], [data-kpress-toc], " +
    "[data-kpress-toc-toggle], .kpress-toc-backdrop, .kpress-overlay-root",
  )) node.remove();

  const style = document.head.appendChild(document.createElement("style"));
  style.textContent = [
    "html, body, .kpress-viewport { height: auto; overflow: visible; }",
    "body.kpress-frame { transform: none; }",
    ".kpress-viewport { block-size: auto; }",
    ".portable-contents { margin-block: 1rem 1.5rem; }",
    ".portable-contents ul { margin-block: 0.3em; }",
  ].join("\n");

  const notices = document.createElement("template");
  notices.id = "asset-licenses";
  const text = notices.content.appendChild(document.createElement("pre"));
  text.textContent = licenses;
  document.body.append(notices);
}
