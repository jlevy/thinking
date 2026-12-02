# Paper 1 Publication Design

The explainer, glossary, critical review, and Lean crosswalk share the KPress reader
shell and the typography, accent, and caption roles from the
[Squares paper design system][squares-design]. The local rules live in
[reading-edition.css](reading-edition.css).
The same build renders web and print.

## Reading and Navigation

- Set sustained prose in the KPress reading face at 18 px on screen and 12 pt in print.
  The web reading column is 35 em.
  Allow the crosswalk to use a wider grid while its introduction stays at reading width.
- Center the reading column in the viewport.
  At desktop widths the contents rail sits in one of two equal side tracks.
  The rail grows with its track up to 22 rem.
  At narrower widths the contents drawer overlays the article.
  Both layouts preserve the center of the text when the contents change.
- Use a centered sans-serif title and italic serif headings for major parts.
  Use the Squares caps treatment for subsection headings and a smaller sans role for the
  levels within them. Stack human oversight, model credits, edition and publication date,
  and manuscript links under the title.
  Start the contents at the major-part level.
  Let readers expand the nested topics through the contents controls.
- Use the KPress sans face for figure labels, filter controls, captions, and navigation.
- Use the KPress page, text, muted, and border colors.
  Derive panel tints from the page color and the Squares teal accent so they follow the
  reader theme. Pair each evidence color with its written status and each plot color with
  a distinct line style.
- Put the reading views in a centered, joined tab strip with the active tab tinted,
  following the [Squares section tabs][squares-tabs]. Each tab links to a separate page
  and marks the active page with `aria-current`.
- Keep PDF and Markdown as format chips above the tabs.
  The PDF chip opens the explainer PDF, and Markdown opens the current text edition when
  one exists.
- Place reader settings at the end of the format row.
  Use the Squares contrast icon and anchor the KPress theme and reading-font menu to
  that control.
- Let the tab strip and the format links wrap at narrow widths.
  Give each tab, chip, and evidence label room for text to wrap within its padding.
  Use flexible grid tracks and let long Lean identifiers wrap.
  Collapse the grids as needed at narrow widths.
- Give opening manuscript links, navigation, and named resources direct links.
  Put supporting citations in numbered KPress notes attached to the claims they support.
  Put explicit Markdown links to the source URLs inside each note.
  Underline external links in the PDF.
- Link selected technical terms to their cited glossary entries.
  Give these links a dotted underline on the web.
  See [the annotation and preview plan](glossary-annotations.plan.md) for placement.

Set the Letter PDF’s side margins to 1.25 inches for a 6-inch reading column.
Use 16.2 pt for major-part headings in print, matching the web heading’s 21.6 px
equivalent while leaving the print body at 12 pt.

## Math Structural Devices

Use one restrained, square-edged blockquote treatment with a visible label and a single
left rule. The label carries the distinction in print and plain Markdown.
Paper 1 uses three roles.

| Role | What it helps readers do | How to use it |
| --- | --- | --- |
| Worked example | Follow the general mechanism on a complete small input. | Put the numbers and a checkable answer together. Put a figure or a longer interactive example beside the block. |
| Notation | Match symbols to their objects at the first equation that uses them. | Put short local meanings near the equation. Link reusable concepts to the glossary. |
| What this shows | See the scope of the immediate deduction. | State the assumptions for the conclusion. Place the block close to the inference it qualifies. |

A separate definition block helps when the reader will reuse the distinction in the next
argument. Use an inline definition for a short term and an entry link for a deeper
lookup. In a formal paper, make a theorem or lemma a numbered statement with explicit
hypotheses and a proof or proof reference.
An explainer can label a shorter passage *Proof idea* when it describes the key step and
links to the complete argument.
A counterexample deserves a distinct label when it refutes a plausible inference.
Keep equation and theorem references addressable with ordinary links.
Use [Ojoshe’s device gallery](https://ojoshe.com/devices/) for presentation examples and
Squares for the paper’s typography and spacing.

## Infographic Geometry

Use square corners for infographic frames, panels, and rectangular labels.
`--edition-infographic-radius` is zero.
Apply `edition-infographic` to HTML visuals and `infographic-panel` or
`infographic-label` to the visual components within them.
Omit `rx` and `ry` from standalone SVG rectangles, including backgrounds and annotation
boxes. Keep geometric marks such as point circles, and use the KPress control radius on
format chips and input controls.

Place figure captions below their visuals, with the figure number in bold and the
caption text in the shared sans role.
Check the web edition in light and dark themes and at phone and desktop widths.
Check the printed PDF for complete figures and captions.
The one-bit example runs in Figure 1 of the web explainer.
The same figure uses its static drawing in print, the offline attachment, and
script-free browsers.

## Standalone HTML

Pass `--standalone` to [the edition builder](build_reading_edition.py) to export the
explainer as an HTML attachment.
The copy embeds the figures, fonts, and rendered math.
Its contents use a native disclosure control, and links to citations remain clickable.

## Build the Reading Edition

From the repository root, initialize the KPress submodule and build into a fresh output
directory. The submodule commit pins the renderer and its browser assets.

```sh
git submodule update --init vendor/kpress
uv --project vendor/kpress --config-file vendor/kpress/uv.toml run --locked --extra pdf \
  python explorations/homotopical-encryption/build_reading_edition.py \
  --chrome-channel chrome --standalone --output "$edition_output"
```

Set `edition_output` to a fresh directory before running the command.
Use the local Chrome channel or omit the flag when Playwright Chromium is installed.
Pass `--definition-previews` for the five-term web pilot.
Pass `--write-glossary` after editing `glossary.yaml` to refresh the tracked Markdown.
Run the builder with `--check-glossary` to validate the Soft Schema record, check
defining emphasis, and confirm the generated Markdown is current without rendering.
The command uses `softschema` and `flowmark` on the command path.

## GitHub Pages

Regenerate the checked-in HTML and PDF together before updating the web edition.
The Publish Explorations workflow on `main` deploys the web bundle under
`/thinking/explorations/` and adds `noindex,nofollow` to each published HTML page.
The PDF travels with the web bundle so the format link resolves from the article.

[squares-design]: https://github.com/jlevy/squares/blob/main/packing/devtools/templates/paper-design.md
[squares-tabs]: https://github.com/jlevy/squares/blob/main/packing/devtools/templates/site-nav.css

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
