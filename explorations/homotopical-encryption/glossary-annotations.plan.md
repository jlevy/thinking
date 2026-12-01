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

## Preview Behavior

Prototype an opt-in behavior in the reading edition using the KPress behavior registry.
Keep the link’s real glossary destination.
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

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
