# Glossary Annotations and Definition Previews

The explainer links selected technical terms to the cited definitions in its glossary.
The next step is to show a short definition in place so readers can keep their position.

## What to Reuse

- The
  [Holloway Reader](https://www.holloway.com/g/equity-compensation/sections/the-holloway-reader)
  offers definitions on hover or tap alongside full glossary entries.
  The
  [Holloway editorial style guide](https://www.holloway.com/g/editorial-style#definitions)
  describes a short defining block that feeds previews, search, and the glossary.
- [Ojoshe’s structural-device guide](https://github.com/jlevy/ojoshe/blob/main/docs/project/structural-devices.md)
  and [rendered gallery](https://ojoshe.com/devices/) give examples of definitions,
  callout treatments, and icon choices.
  Use the [Paper 1 design system](design-system.md) for the reading edition.
- [KPress’s extension example](https://github.com/jlevy/kpress/blob/main/examples/static-site/content/extensions.md)
  registers a glossary behavior over authored markup.
  Its demonstration uses a browser title attribute.
  The reading edition needs a preview that also works with touch and keyboard.

## Annotation and Data

Use [glossary.yaml](glossary.yaml), validated against the
[Soft Schema contract](glossary.schema.json), as the source for term IDs, definitions,
citations, and related terms.
Generate the glossary and the per-page preview payload from that record.
Use the term ID as the glossary anchor and check that every annotated term resolves to
its intended entry. Annotate the first useful mention and repeat only when a reader is
likely to need a reminder.
Keep the definition in the prose where it is necessary to follow the argument.
Use the exact phrase in context as the link label, including a plural or acronym where
appropriate.

Render the same definition in the preview and in the glossary entry.
If a long or notation-heavy definition needs a shorter opening sentence, edit that
sentence in the glossary record so readers see the same wording in both places.
Keep citations and related terms with the full entry.

## Definition Style and Review

Use a complete defining sentence that makes sense when copied out of the paper without
its heading, preceding paragraph, or glossary entry.
Name the scope in the sentence when a meaning is specific to Paper 1. Keep the
definition as brief as accuracy allows.
Put examples, extra notation, local results, caveats, and sources after the defining
text unless the reader needs them to understand the definition.
Joint definitions and genuinely interdependent concepts can need more than one sentence.
Record the reason in the editorial review when a definition depends on its placement.
[Common Doc formatting][common-doc] · [Holloway definition style][holloway-style]

- Bold the complete term within the sentence.
  Use bold there only for terms being defined and their alternates.
  Keep articles and other surrounding words in regular type.
  Use the same defining text and emphasis in the preview and full entry.
- For an alternate, put the entire parenthetical in bold, including both parentheses and
  any “or.” Write one alias as **closed cochain (or cocycle)**, an abbreviation as
  **Harmonic Cochain Problem (HCP)**, and two alternate names as **term (first alternate
  or second alternate)**. Leave ordinary explanatory parentheses in regular type.
  In a joint entry, bold each defined term where its own meaning is introduced.
- Example. A **cochain** assigns one value to each cell of a fixed dimension.
  This sentence works on its own and the reader can recognize the term immediately.
- The Paper 1 builder checks the exact bold spans against authored terms and declared
  alternates, rejects extra bold in a definition or its detail, and verifies stable
  target IDs during the web build.
  Run `--check-glossary` to check Soft Schema, defining emphasis, and the generated
  Markdown without rendering.
- The reviewer reads each definition with the heading hidden.
  Check that the opening identifies the thing and its scope, makes no circular appeal to
  the term, and makes sense without clicking an example or source.
  Verify aliases against usage and confirm the citation supports the precise meaning.
  Typography checks can establish whether the term is marked correctly.
  Review establishes whether the definition works.

Paper 1’s structured `definition` field marks an entry.
Ojoshe’s `🄳` marks a definition block in ordinary Markdown, where no record field marks
the boundary. Both forms can supply the same check.
A glossary generated from records needs only the structured marker.

## Where Definitions Belong

| Reader’s task | Place in the paper | Paper 1 example |
| --- | --- | --- |
| Follow the next step | Explain enough in the sentence or paragraph to keep reading. Link the first helpful occurrence. | The introduction says a Hodge projection keeps the part of the ciphertext along the message directions. |
| Translate symbols while working | Define the notation beside the equation. Put a linked reminder at a later change of task. | Name the vertex, edge, and face spaces beside the two coboundaries. The cochain and cohomology entries link back to this passage. |
| Recall the exact meaning or source | Offer a short preview and a full entry with notation, context, related terms, and cited locators. | The HCP entry identifies which witness selects the answer and links back to the public-class argument. |
| Survey unfamiliar vocabulary | Put an alphabetical index and topic groups on a separate glossary page. Give the index the same stable IDs used by prose links. | Start With the Decoding Problem links four terms in the order those ideas appear. |

Write the preview definition in one or two sentences that make sense in place.
When a symbol or an extension of the definition needs explanation, keep it in the full
entry’s detail. Distinguish a conventional meaning from a paper-specific definition at
the entry.
Use plain links for optional vocabulary and ordinary source notes to support a
claim. In a formal paper, introduce definitions and hypotheses before using them in
theorems. In an explainer, a worked case can precede the general definition.
Both need enough in-page text for a reader to follow the argument without opening a
link.

## Preview Behavior

The opt-in Paper 1 web pilot uses a native nonmodal popover on the first marked link for
cochain, cohomology, Hodge projection, Harmonic Cochain Problem, and public classifier.
The hosted glossary remains available from every other marked term.
This is a local test of the interaction and page-asset contract for a supported KPress
behavior. Keep the link’s real glossary destination.
On desktop, hover and keyboard focus reveal the short definition.
Clicking the term or pressing Enter opens its glossary entry.
On touch, the first tap opens a full-width bottom panel with the same gutters as
footnote previews. Include a clearly labeled link to the full entry.
Escape, the close control, and an outside tap dismiss the preview without scrolling the
article. Returning from the glossary should restore the reader’s previous position.

Give term links a subtle dotted underline and keep the normal focus outline.
The preview must remain legible at mobile widths and with large text.
Use the edition’s typography, colors, spacing, and contrast modes.
The PDF and script-free HTML keep clickable links to the full definitions.

Load the preview code and data only on pages that enable previews and contain an
eligible link. Include only definitions referenced on the page.
Compare an enabled page without an eligible link to its disabled build.
Verify identical page HTML and no additional asset requests or transferred bytes.
Test a short term, a term with mathematical notation, an acronym, a link close to a
footnote, and a repeat mention in a later section.
Cover touch, mouse, keyboard, and navigation with scripts disabled.

Paper 1 supplies the glossary pilot.
Ojoshe supplies a second host example for styled definitions, callouts, and icons.
Reuse a tested KPress pin and native fragment navigation.
Take shared presentation and preview behavior upstream in separate changes once both
hosts exercise the contract.
The homotopical encryption vocabulary stays with Paper 1.

## Fit With the Ultimate Explainer Plan

[Thinking PR #9](https://github.com/jlevy/thinking/pull/9) supplies the right
boundaries. It gives the host ownership of term records and marks, and KPress ownership
of reusable presentation and behavior.
It calls for real links, optional assets selected by page, and a second consumer before
moving presentation or preview code into KPress.

The pilot adds concrete acceptance cases for decisions the general plan leaves open.

- A glossary record has a short defining sentence, optional notation or caveat, a stable
  term ID, references with locators, and an optional link to the proof or teaching
  passage. Generate the web and Markdown glossary and check all targets.
- Section labels and term IDs evolve independently.
  A generated heading slug is unsuitable as the sole identity of a term.
  Common presentation should keep the glossary link and its short definition coupled by
  that ID.
- A preview that includes a link and Close control needs a nonmodal interaction.
  Hover and focus reveal the panel.
  Escape closes it, and the reader can tab from the term into the panel and back.
  On touch, a bottom panel offers the full-entry link.
- Test the math roles separately.
  A definition, worked example, and claim qualification have different reader jobs.
  A callout skin and icon set alone cannot encode them.
  See [the reading design](design-system.md#math-structural-devices) for the Paper 1
  specimens.

[common-doc]: https://github.com/jlevy/practical-prose/blob/main/docs/common-doc-guidelines.md#5-formatting
[holloway-style]: https://www.holloway.com/g/editorial-style#definitions

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
