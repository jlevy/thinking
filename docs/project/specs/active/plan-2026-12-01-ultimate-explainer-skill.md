---
title: Ultimate Explainer Skill
description: Plan for a reviewable workflow that turns technical source material into a first-principles explainer, critical review, and linked web, print, and data editions.
date: 2026-12-01
status: draft
---
# Ultimate Explainer Skill

**Date:** 2026-12-01

**Status:** Draft

**Implementation bead:** `th-7iyd`

## Purpose and Deliverables

Build `ultimate-explainer` for readers who need to understand, evaluate, or improve a
difficult technical work.
Given a paper, software codebase, Lean project, or bundle of sources, the skill produces
a first-principles explainer, a cited glossary, an independent critical review, and
linked views that let readers trace claims back to their evidence.
The explainer shows what problem the original work tackles, why its approach is
plausible, what it establishes, and where the argument or evidence stops.

A full run produces a tabbed KPress site, readable Markdown, a linked PDF, and
machine-readable records.
The author of the original gets specific findings, suggested fixes, and any unresolved
questions that could change the explanation.
A newcomer can build the prerequisites and follow the work’s reasoning.
An expert can go directly to the precise statements, assumptions, derivations, and
evidence. Existing single-purpose skills still serve a quick summary, an isolated copy
edit, or a format conversion.

The explainer earns both readers’ trust by teaching each indispensable prerequisite or
giving a usable route to learn it, while preserving the precision an expert expects.
Make it easy to choose a path on arrival and to return directly to a statement,
definition, example, or check.

The [recipe catalog](#recipe-catalog) describes what users can select.
The [implementation plan](#implementation-plan) defines the build and pilot sequence.
The [skill copy](#implementation-ready-skill-copy) gives the text to package.

## Goals

- **Accessibility.** Assume an intelligent reader new to the immediate subject.
  Explain the motivating problem and a small worked example before relying on unfamiliar
  terms or notation. Respect what both readers can do.
  A newcomer can work from first principles, and an expert can reach the exact argument
  without taking the introductory route.
- **Depth.** Recover the work’s definitions, prerequisites, mechanisms, assumptions, and
  important cases. Show how they connect in prose, figures, and cited records.
- **Context.** Identify the prior work needed to understand the approach.
  Explain each key source’s motivating problem, rationale, and result, then show what
  the current work inherits, changes, or leaves open.
- **Review.** Check explicit claims and implicit premises to the standard of a leading
  expert in the subject.
  Surface consequential errors, omissions, ambiguous terms, credible objections, and
  tests that could settle open questions.
  Attribute the original’s claims and make the explainer’s judgments visible.

## Boundaries

Preserve the original material as a distinct source.
The skill edits its own explainer and derivative artifacts.
Changes to the original author’s files and external publication require authorization
for those actions. Automated validation establishes only the properties it actually
checks. Report access limits and unsupported modalities openly.
The first implementation targets common technical source formats and produces a
reader-edition PDF. Journal-specific production, independent domain certification, and
chat-client-specific attachment behavior are separate concerns.

## Reference Editions and Examples

The Homotopical Encryption Paper 1 edition is the first reference case.
The session started with a pinned manuscript and Lean repository, then added a
first-principles paper, deeper lineage research, a critical correctness review, a cited
Softschema glossary, a searchable Lean crosswalk, and an interactive example.
A second round moved motivation and prior work forward, organized the contents into
major parts, clarified the evidence behind claims, and refined the design across web and
print.

The session suggests three reusable decisions.

| What mattered in the reference case | Design consequence |
| --- | --- |
| A Lean theorem, a successful CI run, and the informal claim answered different questions. A prior-work citation alone did not establish novelty or security. | Track the exact statement, assumptions, scope, and evidence. Give the review and crosswalk their own reader tasks. |
| A worked geometric example carried the intuition. The glossary and crosswalk let readers recover the exact vocabulary and verification trail. | Develop the teaching sequence and the structured records together. Derive the alternate views from stable claim and term IDs. |
| Desktop centering, mobile chips, citation styling, and wider PDF margins needed rendered checks. Later work identified glossary previews and footnote return navigation. | Use one publication profile across the views and test the actual navigation and PDF. Treat preview and return-link behavior as candidate KPress regressions, with ordinary links as the fallback. |

Squares Part I supplies the editorial pattern.
Put the result and roadmap up front, teach the mechanism with an understandable case,
and explain the role of each certificate at the stated level of verification.
Its design system shows how KPress, shared typography tokens, paper layouts, and site
navigation can have distinct owners.
The Homotopical Encryption edition applies that pattern to a different subject and
paired the reading views with Markdown and PDF format links.

Use Ojoshe’s [structural-device guide][ojoshe-devices] and
[rendered gallery][ojoshe-gallery] for examples of definition blocks, semantic callouts,
and icons with visible labels.
Keep Squares as the reference for the publication layout.
Choose devices that help readers identify a definition, warning, or example.
Ojoshe’s catalogs and source dialect adapters belong to its host.

## Design

### Work Products and Delivery

| Output | What readers can do with it |
| --- | --- |
| Normalized source bundle | Inspect an accessible transcription or conversion, jump to the original, and identify any inaccessible or uncertain passages. |
| Explainer | Read a standalone paper with a question, result, worked examples, prior work, derivation or mechanism, and calibrated limitations. |
| Critical review | See what was checked, which issues matter, what the author could clarify or fix, and what remains unresolved. |
| FAQ | Find first-read questions, technical distinctions, and clearly marked gaps, with links to exact passages or sources. |
| Clarifications register | Give the author or reviewer a working list of consequential questions, the evidence already checked, the passages affected, and the next action. |
| Glossary | Find a cited definition in context, distinguish nearby concepts, and follow related terms. |
| Crosswalk and figures | Navigate between claims and source sections, formal declarations, code, data, or experiments. Use a diagram, comparison, or interactive when the relationship is easier to see than to read. |
| Edition bundle | Read the tabbed site, download the explainer PDF and Markdown, or inspect machine-readable records and schemas. |

Keep the source originals, normalized Markdown, authored Markdown, and structured
records distinct from generated files.
Export each prose view’s Markdown and an index of the data files.
Use the paper slug for public filenames and stable anchors for cross-links.
Keep source revision, edition version, and build revision as separate fields.
Update the edition version for substantive revisions under the host project’s policy.
A layout, tooling credit, or site metadata change alone keeps the edition version.
Credit the original author, actual writing and review models, and confirmed human
oversight as applicable.
Link the original work and its repository, plus Practical Prose and KPress in a short
tooling note. Use plain publication dates.

### Recipe Catalog

When a user requests a full explainer, recommend the sequence below, with local editions
as the endpoint. When a user names a recipe or a subset, honor that selection.
State which existing inputs meet its prerequisites, what the recipe will produce, and
which limits follow from missing evidence.
Read the source and perform the checks essential to the requested work.
Offer a separate recipe if filling a gap would materially expand scope.
Include the FAQ by default on a full explainer.
It can be omitted or requested on its own.
A selected recipe keeps its requested scope.
Accept a user-supplied artifact at any handoff once its version, scope, and fitness for
the selected task have been checked.

| Order | Recipe | Start with | Deliver |
| --- | --- | --- | --- |
| 1 | Prepare Sources | Originals, repositories, URLs, or an existing source inventory | Accessible sources, a source map or normalized Markdown as appropriate, and an access and verification report |
| 2 | Research Context and Evidence | A source set and research scope | A cited account of prior work, a source register, and evidence and claim records |
| 3 | Write the Explainer | The source and enough evidence for its central claims | A first-principles paper draft and its remaining evidence questions |
| 4a | Build a Glossary | Source text, a draft, or a term list | Cited term records and a readable glossary |
| 4b | Build a Crosswalk | Claims and the available source, proof, code, data, or experiment targets | A mapping and a reader view that shows scope, gaps, and partial coverage |
| 4c | Explain Visually | Reader tasks, examples, and any visual preferences | A justified selection of figures and formats, checked outputs, and static alternatives where needed |
| 4d | Build an FAQ | Reader brief, draft, evidence, and first-read findings when available | Cited answers to fundamental and technical questions, with visible statuses for unresolved entries |
| 5a | Review Technical Claims | The original or derivative under review and its available evidence | Material findings, independent checks where possible, and proposed fixes |
| 5b | Review Structure | A draft, evidence records, and the reader brief | An outline and inference audit with located findings and prioritized structural changes |
| 5c | Improve by Adversarial Review | A coherent draft, reader brief, evidence, and publication profile | Independent explanatory, correctness, presentation, and citation and cross-reference findings, with repairs and retests in scope |
| 5d | Edit and Evaluate | The prose, reader brief, and any findings to incorporate | A revised draft or review, with Practical Prose findings and a retest record as requested |
| 6 | Build Local Editions | Selected Markdown views, assets, and any data records | A verified KPress web bundle, Markdown, PDF, and the selected data downloads |
| Optional | Publish to GitHub Pages | A checked bundle, a destination, and authorization to publish it | A live URL and verification of the deployed files |
| Return | Revise an Explainer | A prior edition plus revised sources, the current skill, or new editorial direction | A revision report and updated views with traceable rechecks |

Schedule companion recipes in parallel when their inputs are ready.
Gather FAQ candidates in the first-reader pass and finalize the FAQ in time for the
final source audit. A review of the original can run alongside drafting.
Run the structural and adversarial reviews before edition production.
The loop can reuse a current, independently recorded technical or structural pass that
covers the same draft and scope.
A user can request a single review pass, a glossary directly from a paper, a technical
review with no rewrite, or local editions from existing Markdown.
Build navigation from the outputs available.
Record selected recipes, inputs reused, and checks completed in the run manifest so
another recipe can resume the work.
Open-ended requests can use the full local sequence.
Treat live publication as a separate opt-in even when the user requests every editorial
recipe.

When revisiting an edition, start with Revise an Explainer.
Its change inventory selects which earlier recipes need to run again.
Track each output and check by the source, record, guidance, and build inputs it used.
Invalidate changed dependencies and their consumers transitively.
On a new source revision, put every existing check under reconciliation.
Reuse a prior result only when its inputs are equivalent at the necessary scope, its
locators still resolve, and the reason for reuse is recorded.
When a trustworthy prior manifest is unavailable, recheck the affected source and all
dependent outputs. If the affected set cannot be bounded, reread the full revised source
and recheck every published claim and view.
Preserve the last complete edition until the replacement passes.

Keep the catalog, selection rules, and default order in `SKILL.md`. Give each recipe its
own short reference with a trigger, inputs, steps, output, and check.
Share the editorial, evidence, and publishing guidance by reference.
The recipes use the seven-stage workflow below as their common handoff model.

### Codebase and Lean Inputs

Prepare Sources selects the repository profile when a codebase or Lean development is
the primary source. Begin with a representative behavior or theorem and bound the review
to the entry points and dependencies needed to explain it.
Keep the source files as primary evidence.
Build a Markdown source map and cite selected excerpts at the pinned revision.
Keep intended, implemented, and observed software behavior distinct.

For a Lean-only input, derive the explanation from named declarations and their
statements.
Give the reader the problem, a small instance, the essential definitions, and
a proof map.
Mark whether an edge represents an import, an evidenced proof dependency, or
the explainer’s correspondence.
Give each declaration its precise hypotheses and conclusion, the target diagnostic and
axiom report if available, and the reviewer’s assessment of which prose claim it
supports. The same crosswalk works when there is no manuscript.
Link the pinned declaration and present unchecked or partial correspondences next to the
claim.

Treat a repository’s build configuration, dependencies, and custom tools as executable
input. Preserve the source checkout.
Use an authorized, isolated environment for execution and retain the exact effective
toolchain, dependency revisions, target, inputs, and diagnostics.
Source inspection remains useful when a check cannot run.
[Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) ·
[Lake reference](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/)

### Run Sequence

The seven stages define handoffs.
Research and review can send earlier work back for revision.
Glossary, crosswalk, figure development, and production can overlap once their inputs
stabilize.

1. **Extract and clean up.** Inventory every supplied item and resolve referenced
   resources that the run needs and can access.
   Preserve originals or stable pointers with version, date, and checksum where
   available. Prefer native Markdown/TeX/HTML, then layout-aware PDF or OCR extraction
   when needed. Keep section, page, theorem, table, figure, code, and footnote locators.
   Check section and figure coverage, link resolution, reading order, and fragile
   excerpts such as equations and tables against the source.
   Mark partial extraction and discrepancies at their location.
   The handoff is readable source Markdown and an inventory of retained and missing
   material.
2. **Research and validate.** Seed the source register from the original’s references,
   including those ultimately unused.
   Search backward, forward, and across adjacent approaches using recorded queries and a
   cutoff. Open primary sources and record a precise locator, findings in plain language,
   and how each source bears on the work.
   A strong model such as Astra or Fable judges relevance, compares alternative
   lineages, and checks for important omissions.
   The research pass verifies that citations support the intended claims and records
   disagreements, exclusions, and access gaps.
   Stop expansion when the motivating lineage, material alternatives, and serious
   counterevidence are covered for the declared scope.
3. **Write the paper.** Use the strongest available writing model for the full draft.
   Open with the immediate problem, why it matters, and a scoped statement of the main
   result. Give the reader a concrete example or object and a route to the exact
   statement. Then step back to the larger problem and its history when those need room
   of their own. Return to the mechanism, argument, verification, and implications.
   Adapt that order to the subject.
   Keep needed background in the main paper by default.
   Ask the operator before moving substantial background to an appendix or companion
   document unless they have already chosen that approach.
   Keep major parts few, nest deeper topics, define terms before relying on them, and
   use appendices or companion views for material a first reading can skip.
   Preserve essential derivations and give experienced readers direct links to the exact
   statements, premises, and detailed evidence.
   State what an analogy explains and where its correspondence ends.
4. **Develop the glossary and crosswalk.** Inventory terms, symbols, aliases, and
   concepts that carry the argument.
   Give each term a stable ID, a defining sentence in the source’s sense, and a
   citation. Include the full boldfaced term in the sentence so it reads on its own.
   Add a simpler reading, example, or related term where useful.
   Link the first useful mention and repeat links only where readers need help.
   Connect claims to precise source locators and any available implementation,
   formalization, or experiment.
   Display assumptions, missing counterparts, partial correspondence, and provenance of
   the check. A static table can serve a small crosswalk.
   Add search, filters, or a dependency diagram when the mapping warrants it.
5. **Develop the visuals.** Ask about editorial involvement at intake when the request
   leaves it open. Compare formats for each major teaching problem and propose the
   smallest set that covers the reader tasks.
   Select a static figure, interactive, animation, or another form from the evidence and
   publication constraints.
   Use the host design system and give moving and interactive figures a static
   equivalent. Validate what the figure and caption imply, including edge types,
   uncertainty, and where an example stops.
6. **Review and improve the draft.** Audit the outline and central inferences, then run
   explanatory and correctness passes over the complete draft.
   Reconcile them and update the FAQ with material first-read questions when selected.
   Then have a dedicated reviewer audit citations, links, and crosswalks against the
   revised snapshot, including FAQ answers and their links.
   The expository presentation pass can run alongside that audit or after it.
   Bring what readers ask, what evidence supports, and how the edition presents it into
   a single repair and retest round.
   Reopen affected checks after each substantive fix.
   Continue until material findings have verified dispositions or accurately stated
   limits.
7. **Build and verify the editions.** Use a pinned KPress build from the same source for
   web and print. Render the shared publication shell, format links, citations, and
   views. Check the generated site and PDF, including external URI annotations.
   Keep a standalone HTML attachment as an export option when offline reading matters.
   For an authorized web release, use the host’s supported deploy path.
   An unlisted Pages route, when requested, is publicly reachable by URL even if absent
   from the index and marked `noindex`. After edits, verify the same structure in the
   contents rail, Markdown outline, and PDF. Retain the review findings, dispositions,
   and evidence for checks that a later editor may need to rerun.

When delegation is authorized and available, assign research relevance, explainer
writing, glossary and crosswalk, independent technical review, and publishing QA as
distinct responsibilities.
Parallelize independent work and merge through the evidence records.
Give reviewers the source and claim to check before showing them the authoring agent’s
verdict. When working without agents, use separate reviewer contexts where possible and
record the actual review method.
The integration owner resolves disagreements and retains credible dissent.

### Evidence and Softschema Contracts

Use the [Softschema guide and spec][softschema-guide] for record boundaries.
Use YAML for values the renderer or a later agent consumes.
A frontmatter Markdown record can carry narrative context beside its payload.
Standalone YAML works for collections.
Use project-scoped, versioned contract IDs and local compiled schemas.
Start permissive while a field’s meaning is settling.
Enforce stable handoff fields and validate them with
`softschema validate --require structural`. Run semantic or cross-record checks
separately where needed and record which checks completed and their verdicts.
Keep source-derived data untrusted.
Compiled-schema validation needs no executable source model.

| Record | Proposed stable fields |
| --- | --- |
| Source and research candidate | ID, canonical URL or local pointer, revision or access date, kind, extraction status, reading status, and locators. Record relevance, reason, and relationships for considered sources. |
| Evidence and claim | Claim ID, exact statement and scope, assumptions, evidence IDs with locators and their role, and verification status or limits. Evidence may be a source passage, a replayable check, or a stated assumption. |
| Citation or link check | Stable ID, citing artifact and locator, claim ID or navigation purpose, expected target kind and locator, source ID and revision for external evidence, checked revision, outcome, evidence or reason, and review method. |
| Glossary term | ID, canonical label, defining sentence with Markdown emphasis, sources with locators, and optional displayed alternates, search aliases, notation, related terms, and example. |
| Review finding and crosswalk link | Stable ID, claim and target IDs, pinned locators for both ends, relation and direction, abstraction levels, assumptions or scope differences, basis for the match, explicitness, coverage, and check status. Findings carry severity, consequence, repair and retest disposition. |
| Clarification | ID, kind, state, source snapshot, affected claims or passages, evidence checked, one question, consequence, and any work it blocks. |
| FAQ entry | Stable question ID, subject group, public question, status, supported answer or known portion, source and explainer locators, outstanding point when open, and checked revision. Keep any association with a private clarification in working records. |
| Edition manifest | Source identities, edition and build identity, skill and guidance versions, selected recipes, artifact paths, dependency IDs and fingerprints, check results, and access or publication settings. |

Check unique IDs, resolvable links, and registry membership across files.
Reject generated glossary and crosswalk pages that drift from their source records.
A schema can check whether a citation is present.
The final reviewer checks that its locator and content support the assertion.
Give each check a small independently reviewable record.
Batch source access and link resolution where useful, then review individual claims
without losing their context.
Record verdicts by check ID, not by batch.
Use the same defining sentence and emphasis in the full entry, print, and any preview.
Put preview behavior behind an accessible opt-in pattern.

Maintain two independent axes.
The **evidence status** records what supports a claim, such as source-reported, derived,
reproduced under stated inputs, formally checked in a stated scope, or unresolved.
The **inference rung** records the move the writer is making, following Practical Prose
R1: observation, judgment, interpretation, implication.
Each material upward step has its own warrant or named assumption.
Keep sourced facts and contextual observations distinct from assessment, and put
conjecture or speculative relevance in visibly qualified prose.
Use internal rung tags where they aid audit.
A formal result can support an observation about what was proved while leaving the
application-level interpretation open.

#### Clarifications Register

Use the register across recipes when uncertainty could change a claim, a reader’s
understanding, or an editorial decision.
Search the available sources and logs first.
Ask the user only for information or choices they can supply and that would change the
result. Group independent questions where possible.
Continue unaffected work and mark any narrower claim the evidence supports.
A requested clarification list can be empty.

Use `clarification-needed` for a missing fact, intent, or preference, `review-needed`
for a judgment an author or reviewer should check, `research-needed` for evidence the
agent can seek, and `check-blocked` for a specific unavailable check.
A `blocks` value names the affected claim, recipe, or release gate and uses an empty
list for optional work.
The register keeps questions and responses in the working files.
An author view can list them by state and passage.
Readers see only separately approved notes that affect how they should read the
published result.

Suggested `work/clarifications.md` with one fictional item:

~~~markdown
---
title: Unresolved Questions
softschema:
  contract: ultimate_explainer:ClarificationRegister/v1
  schema: schemas/clarifications.schema.yaml
  envelope: clarifications
  status: enforced
clarifications:
  items:
    - id: Q-007
      kind: clarification-needed
      state: open
      snapshot: source-demo-v1
      affects: [claim-api-order, passage-order]
      evidence_checked: [src-sort-entry, doc-api-contract]
      question: Is preserving input order for tied keys part of the public API?
      consequence: Determines whether the guide can promise stable ordering.
      blocks: [claim-api-order]
      reader_note: The example preserves the input order of ties. The API guarantee is unresolved.
---
# Unresolved Questions

The example covers the observed ordering. The API contract leaves the guarantee open.
~~~

Suggested compiled structural binding at `work/schemas/clarifications.schema.yaml`:

~~~yaml
$schema: https://json-schema.org/draft/2020-12/schema
x-softschema:
  contract: ultimate_explainer:ClarificationRegister/v1
type: object
additionalProperties: false
required: [items]
properties:
  items:
    type: array
    items:
      type: object
      additionalProperties: false
      required: [id, kind, state, snapshot, affects, evidence_checked, question, consequence, blocks]
      properties:
        id: { $ref: '#/$defs/text' }
        kind: { enum: [clarification-needed, review-needed, research-needed, check-blocked] }
        state: { enum: [open, resolved, deferred] }
        snapshot: { $ref: '#/$defs/text' }
        affects: { $ref: '#/$defs/ids', minItems: 1 }
        evidence_checked: { $ref: '#/$defs/ids' }
        question: { $ref: '#/$defs/text' }
        consequence: { $ref: '#/$defs/text' }
        blocks: { $ref: '#/$defs/ids' }
        request_ref: { $ref: '#/$defs/text' }
        resolution:
          type: object
          additionalProperties: false
          required: [summary, evidence_refs, checked_snapshot]
          properties:
            summary: { $ref: '#/$defs/text' }
            evidence_refs: { $ref: '#/$defs/ids', minItems: 1 }
            checked_snapshot: { $ref: '#/$defs/text' }
        revisit_when: { $ref: '#/$defs/text' }
        reader_note: { $ref: '#/$defs/text' }
$defs:
  text: { type: string, minLength: 1 }
  ids:
    type: array
    uniqueItems: true
    items: { $ref: '#/$defs/text' }
~~~

Run `softschema validate work/clarifications.md --require structural`. Check unique item
IDs, resolvable snapshots and references, and valid state transitions across records.
Use `request_ref` to point to the question sent and its snapshot.
A resolved item needs a `resolution`, and a deferred item needs `revisit_when`. Attach
the answer and recheck the affected claim and its dependent views before resolving it.
Keep IDs across revisions and reopen items whose recorded resolution no longer applies.
Treat `reader_note` as a draft field.
Require explicit approval of the individual reader note before exporting it, and test
bundles, search data, and downloads for exposure of the working register.

For a material gap, place an ordinary Markdown block beside the affected passage, with
the supported portion and the unresolved limit.
Preserve it across HTML, Markdown, and PDF, with a text label that works without
scripts:

> **Under construction.** The example preserves the input order of ties.
> The API guarantee is unresolved.

### Squares Publication Profile

Use the [Squares design system][squares-design] and [site tab styles][squares-tabs] as
the reference, with KPress owning generic rendering and the profile owning its
paper-specific layout and tokens.

- Give Explainer, Review, Glossary, and any FAQ, Crosswalk, or interactive view their
  own URLs and shared shell.
  Use ordinary navigation links with `aria-current` for the visual tabs.
  Put Markdown and PDF in a separate format row and anchor reader settings to the
  Squares contrast icon.
- Keep the reading column centered with or without a contents rail.
  Let the rail grow where there is room and overlay the text on phones.
  Put major parts in the initial contents view and nest supporting topics.
  Verify long labels, tabs, and chips wrap inside their bounds.
- Use the shared serif prose, sans display and controls, italic serif major headings,
  and one theme-aware accent.
  Use square corners for infographic panels and labels.
  Set a narrower print measure with generous side margins.
  Use the Paper 1 Letter baseline of 1.25-inch side margins and 16.2-point major
  headings as a verified starting profile, then check actual pages at the target paper
  size.
- Link named resources directly.
  Attach supporting citations to their claims as numbered notes with real URLs and
  usable return links.
  Verify underlined external links and annotations in the PDF. Test equal mobile
  footnote preview widths and small gutters, direct return to the originating reference,
  and accessible term previews where supported.
  Keep plain glossary links usable with scripts disabled.
- For interactive features, verify keyboard and touch paths, light and dark themes, and
  equivalent static meaning in print.
  Offer offline HTML with the assets embedded when requested.
  A hosted URL remains the normal sharing path for chat previews.

#### KPress Changes Across Publishing Modes

Check candidates against KPress’s [runnable examples][kpress-examples] and its
[public contract][kpress-contract]. Reuse the existing shell slots, TOC, links, asset
manifest, export entry points, and extension registry on the tested pin.
For each candidate, reproduce the gap, identify any existing upstream work, and state
the expected behavior in ordinary, customized, and embedded documents.

| Candidate | Consolidation and acceptance |
| --- | --- |
| Footnote previews and returns | [KPress #89][kpress-mobile-pr] covers the shared mobile width and direct return behavior. Check short and long previews, repeated references, and script-free anchors on the pin a consumer adopts. [Ojoshe #13][ojoshe-upgrade-pr] exercises native KPress heading IDs and footnote anchors in that host. |
| Definitions, callouts, and icons | Use the Ojoshe guide and gallery to evaluate semantic treatments and fallbacks. Keep device names, dialects, and vocabulary with the host. Propose a separately selectable presentation feature only when another consumer needs the same behavior. Keep labels readable without icons and preserve the callout body in print and script-free views. |
| Definition checks | Paper 1 pilots the defining sentence in a Softschema field and validates its Markdown with a local `--check-glossary` command. Ojoshe marks definition blocks with `🄳`. If the shared checks prove useful in both hosts, propose a host-neutral `kpress.definitions` subpackage and an optional `kpress definitions check` command. Use local validation until a shared interface ships. |
| Definition previews | Prototype with the existing behavior registry and the Paper 1 annotation plan. If a second consumer needs the same behavior, propose a documented, opt-in preview with real anchor navigation, keyboard focus and dismissal, touch support, and theme inheritance. Use authored term IDs for glossary links. Keep glossary data, term matching, and page markup specific to each consumer. |
| TOC, tabs, and downloads | Reuse the newer docking and viewport-lock fixes on a verified pin. Upstream a layout, navigation, or format-action hook only if existing slots and tokens cannot express the common need. Verify short and long documents, host-wrapped fragments, centering with and without a rail, and drawer-to-dock resize. Keep Squares tab styling, tab labels, and view routing in the publication profile. |
| PDF and custom figures | Contribute to the existing [print research][kpress-print]. Test that generic print hooks preserve static meaning for figures and interactive components, clickable external and internal links, and a legible reading measure. Keep Letter dimensions, typography overrides, and figure geometry in the profile. Check browser print and generated PDF on both long-form and small fixtures. |
| Assets, nested routes, and offline export | Reuse the manifest and public asset materializer. Add a minimal nested-route regression if root-relative output breaks at a project base path. Route complete offline export to the existing offline backlog. Test a self-contained candidate with networking disabled, including fonts, figures, and math. Preserve linked, hashed, and host-served modes. GitHub Pages staging and indexing options remain host recipes. |

KPress tests its public contracts with self-contained fixtures and its own static-site,
wrapped-fragment, and typed single-document examples.
A KPress test must run without access to consumer repositories.
Keep the contract, migration notes, and local regression fixture together for a
public-interface change.
Give consumers documented hooks and observable build, asset, navigation, and export
outputs they can assert.

Each optional KPress feature must add **zero page bytes and zero requests when unused**,
including when a project enables it for other pages.
Emit its assets only when the host enables the feature and the page uses it.
Keep feature HTML, inline code or data, styles, scripts, icon assets, and preloads out
of the unused page and its shared base assets.
Compare the same plain fixture before the change, with the feature disabled, and with it
enabled but unused. Check output bytes, the asset manifest, and a fresh browser request
log. Use a page that exercises the feature as a positive control and check that it loads
only the assets it uses.

Each downstream client owns its upgrade checks and runs them on the proposed pin before
adopting it. Ultimate Explainer checks Paper 1’s web and PDF editions.
Squares checks its long-form papers.
An Ojoshe upgrade checks custom chrome and nested paths in its own checkout.
[Metabrowser][metab-kpress] checks host theme, scrolling, asset loading, and untrusted
Markdown in its embedded reader.
Each client covers the interactive and fallback paths it uses.
An integration failure can supply a minimal independent KPress reproduction when it
demonstrates a shared contract defect.

#### Optional GitHub Pages Recipe

Use [Paper 1’s Pages workflow][paper1-pages] as a reference and follow the host’s
existing publishing setup.
The recipe begins with the verified output of Build Local Editions.
It can produce a staging preview, or carry out an authorized deployment.

1. Identify the destination repository, Pages publishing source, public base path, and
   visibility. Preserve existing routes and use an edition subpath for a new sibling when
   needed. Keep an unlisted edition out of indexes and sitemaps and emit `noindex` on its
   HTML. An unlisted public URL is still public.
2. Stage only the approved public artifact set in a fresh directory.
   Include HTML, PDF, Markdown, assets, and approved data downloads.
   Leave source captures, working notes, credentials, and local paths outside the staged
   artifact. Serve the staging directory under the intended project prefix and check
   tabs, assets, deep links, and downloads before publishing.
3. Reuse the existing Pages workflow, or propose a small one when the user has
   authorized setup. For an artifact-based workflow, assemble and verify the entire host
   site with the new edition, including representative existing routes, and publish that
   checked artifact. For branch-based publishing, limit changes to the approved paths.
   Follow the documented configuration, upload, and deployment actions with pinned
   versions for custom workflows.
   Scope deploy permissions and triggers to the release path and branch.
   [GitHub Pages workflow documentation][pages-workflow].
4. Check that the deployment completed.
   Open the live article at its final URL, test tabs and download links from that path,
   and compare the live PDF and key outputs with the checked artifact.
   Record the deployed revision and the last known good artifact for rollback.
   Return the live article and links to the formats built.

### Structural Review Before Production

Apply [Practical Prose F1][pp-organization] to the hierarchy and [R1][pp-discipline] to
the order of reasoning.
Start from the reader’s tasks and the existing outline.
Give each major part a distinct purpose.
A technical paper might use separate parts for the problem and its factual context, the
construction or argument, and its verification and limits.
Put an interpretation or forecast in a section that names it.
Group prerequisite topics, examples, and subclaims under the parts they serve.
A codebase or Lean project can use different parts to serve the same reader tasks.
Test the progression with the headings alone and compare it with the web contents rail
and the PDF bookmarks when editions are built.

Audit each central inference in order: observation, judgment, interpretation, and
implication.
Keep separate sentences and retain a warrant or explicit assumption for each
move. Distinguish what a source reports from what a check reproduces.
Where the evidence stops, bound the claim and name any open question separately.
Keep working rung tags in the review and records.
In the published version, keep the distinctions visible through headings, wording, and
evidence links. F1 checks the arrangement, R1 checks the sequence of reasoning, and R2
correctness checks still examine whether the inferences hold.

### Iterative Adversarial Review

Use [Improve by Adversarial Review](#referencesimprove-by-adversarial-reviewmd) on the
first complete reading draft, then revisit passages after substantive revisions.
Start the paired explanatory and correctness reads on the same snapshot.
After their repairs and retests, assign a separate agent when authorized to perform the
final citations and cross-references pass.
The expository presentation pass may run alongside that audit or follow it.
Recheck any audited material changed during editing.
The explanatory reviewer gets the reader brief and intended reading path.
The correctness reviewer gets the original, evidence and current explainer.
The presentation reviewer gets the publication profile and applicable editorial
guidance. Keep the first findings separate until integration.

Use a strong available model for the explanatory pass.
The reviewer reads the document in order as someone “100% intelligent and 100% ignorant”
of the subject, using only background declared in the reader brief and material
available at each point.
Record what they would ask, where, and what they cannot follow until it is answered.
This tests the first reading before a score, summary or author explanation can supply
missing context. [Common Doc Guidelines §4][pp-common]

The correctness audit includes a leading expert’s reading standard.
Check whether an informed specialist could scrutinize the treatment as a rigorous
account of the work.
Use an independent subject-matter expert when available and authorized.
Identify a model’s expert-perspective read as such and retain gaps that still warrant
specialist review.

Compare the explanatory and correctness findings on the same central claims.
This applies the ‘100% intelligent and 100% ignorant’ standard.
The newcomer can acquire the prerequisites needed to understand the reasoning, and the
expert can confirm that the accessible treatment preserves its force and limits.
Check both first arrival and a later lookup.
The editor fixes the prerequisite, explanation, definition, or presentation where the
reader needs it. The final source audit covers coverage and accuracy for internal and
external links. For technical inputs, verify each material correspondence across levels
of abstraction, from the reader-facing statement to the exact source, behavior,
declaration, measurement, or proof obligation.
Use claim-level citations and direct links when no separate crosswalk is useful.
A citation can carry extended background if the nearby text gives the answer needed to
proceed and explains what the cited passage adds.
An essential derivation or premise stays available within the edition.
Retest findings on the revised draft, including affected companion views.
Preserve open questions with an accurate claim boundary.

### Visual Selection and Review

Ask about the user’s role at intake unless their preferences already answer the
question. Offer automatic selection, selection guided by their preferences, or a
shortlist for sign-off.
In every case the agent proposes the formats and count.
Compare at least two plausible approaches for each central concept that benefits from a
visual. Pick the smallest set of figures that gives each reader task adequate coverage.
A run can use zero figures when prose and tables meet the brief.
One figure can serve multiple compatible questions.
Where the user requests sign-off, confirm the shortlist before producing those figures
and continue independent work.

Rank candidate figures by the inference they let a reader make and how early it helps
the argument. Ask the reader’s question before choosing a format.
For a comparison, keep shared inputs fixed and align repeated inputs where helpful.
Show the outcomes an aggregate can hide when that difference matters.

Draw the static reasoning path first.
A static diagram carries a stable relationship or small sequence.
An interactive earns its cost when the reader needs to change inputs, probe cases, or
inspect a hierarchy.
A short animation can make a transformation or sequence readable when state changes are
essential, with a storyboard or keyed frames for print.
For network diagrams, try a readable 2D drawing first.
Use a third dimension when space or depth carries meaning or a test shows it improves a
specific navigation task.
For directory data, choose a treemap for approximate part-to-whole comparison and
provide exact values in a companion list or table.

Use examples from open-source work where they help explain the choice.
Squares shows how small Canvas and SVG figures can combine with ordinary controls and
readouts. Metabrowser shows weighted hierarchy, drill-down, and explicit treatment of
small cells and excluded data.
The Paper 1 pilot aligns the same input values across comparisons to show which changed
condition causes a different result.
It also uses one representative static state when that state preserves the claimed
comparison. The [visual tool reference](#referencesvisual-toolsmd) covers formats and
independent libraries.
Adopt the host’s typography, semantic colors, and label rules.
Keep source and dependency versions reproducible and feature assets local to pages that
use them.

### Practical Prose Acceptance

Apply the seven [Practical Prose principles][pp-principles] through the
[guidelines][pp-guidelines], [rubric][pp-rubric], and
[full-edit workflow][pp-full-edit]. Audit all applicable dimensions across Purpose,
Expression, Form, Reasoning, Grounding, and Judgment.
Start with the reader’s task, check evidence and reasoning distinctly from wording, then
apply meaning-preserving changes.
Record substantive revisions and keep unsupported changes to the original as review
findings. Apply the [Common Doc Guidelines][pp-common] rigorously to every authored
durable document, including skill copy, editorial reports, companion views, repository
instructions, and release notes.
Apply the relevant Practical Prose rules to each document’s purpose and reader, with
AI-prose correction and the configured Flowmark pass.
Review generated editions against their authored source and validate their format and
navigation. Preserve source originals.

Use the following crosswalk when reviewing a pilot.
Rule numbers refer to the [dimension guidelines][pp-guidelines]. The
[practical guide playbook][pp-guides] already covers audience research, terminology,
expert consultation, layering, and curation.

| Principle | Existing guidance | Evidence from the edition |
| --- | --- | --- |
| Purposeful | P1.1, P1.5–7 and P2.1–2 | The opening names the reader’s problem and gives a route to the result. |
| Truthful | G2.1–4, R2.3–4 and J3.2 | Check whether the source supports the exact statement, including assumptions and the strongest alternative explanation. |
| Essential | P3.2, P4.1, R4.4 and G3.4–5 | Each cited predecessor explains a dependency or difference. A reader can follow every indispensable intermediate step. |
| Lucid | E2.3–4, R2.6 and F1.4 | Trace the example in reading order, checking when each term is introduced and what each figure explains. |
| Verifiable | G1.2–4, G1.6 and R1.3 | Open a locator, replay a reported check where feasible, and identify exactly which inference the evidence warrants. |
| Maintainable | F1.6–7, F2.2 and F3.1 | Follow the same named term and claim across editions after rebuilding from a pinned source. |
| Humane | P1.6–7, E1.6 and the rubric’s reader-respect modifier | A newcomer can reach the example, look up an unfamiliar term, and resume the argument without losing their place. |

Use the [quick checklist][pp-checklist] for the four separate high-stakes passes: lint,
claim, reasoning, and purpose.
A technical reviewer records their conclusion, source locator or replay conditions, and
uncertainty before seeing the writer’s verdict.
Keep the first judgment and explain how any material disagreement was resolved.
Identify self-review, fresh-context review, and external expert review accurately.
The full editor applies meaning-preserving E1–E3 and F1–F3 fixes.
The editor flags changes to claims, sources, scope, and reasoning for a decision.
The explainer’s author can accept a finding, cite the evidence, revise the derivative,
and request a recheck.
Proposed changes to the original go to its author.

Before drafting, choose a reader task and a success condition for each pilot.
For example, ask a newcomer to predict what changes when a worked example loses an
assumption, then find the passage that justifies their answer.
Withhold the answer and record the attempt, where the reader got stuck, and any help
given. After revision, use a comparable unfamiliar case.
Label a model simulation explicitly and record unobserved human outcomes as such.

Score the same artifact type against the same brief before and after revision.
Give a passage and rule for each assessment.
Use each dimension’s NA anchor for inapplicability and ERR for an assessment failure.
Carry either sentinel from G1 to G2, P1 to G3, and R2 to R4. Report both counts
separately and exclude them from means.
The pilot’s provisional 4/5 floor applies to scorable R1, G1, G2, and J1. An ERR on a
central check leaves the gate open until reassessment.
Keep the original task and claim sample visible so cutting difficult claims cannot
manufacture improvement.
Report reader-task failures and material correctness defects even when scores rise.
Record justified deviations with the rule, reader outcome served, and risk introduced.
An unresolved central defect blocks release.
An accurately qualified open research question may remain.

### Skill and Upstream Ownership

Start with a concise discoverable `SKILL.md`, plus a customizable outline and references
for evidence and editorial review, the Softschema contracts, and publishing.
Add scripts only for repeatable transformations or checks with defined inputs and
outputs. Reuse the existing extraction, Softschema, Practical Prose, and KPress
interfaces. The first implementation needs no new cross-repo API to complete the
reference case. Pin tested inputs and the KPress release or owned submodule commit for
reproducibility. Favor a current compatible first-party revision when adopting a fix.

| Owner | Keep or send there |
| --- | --- |
| Ultimate Explainer | Stage handoffs, evidence vocabulary, domain-agnostic templates, cross-view wiring, and integration checks. |
| KPress | Shared renderer and reader contracts, documented integration interfaces, migration guidance, and self-contained regression fixtures. |
| Softschema | General validation, migration, diagnostics, or composition improvements. Explainer-specific contracts stay with the skill. |
| Practical Prose | General editorial guidance, assessment improvements, and examples that transfer across documents. |
| Squares | Its own paper/site design source, fixtures, and adoption of shared features that improve its real pages. |

#### What Practical Prose Already Covers

Use [Common Doc §§1, 2, and 4][pp-common] for rapid orientation, progressive disclosure,
and the intelligent reader with no subject background.
[P1][pp-suitability] covers a useful opening and links to depth.
[P4][pp-depth], [R2][pp-soundness], and [R3][pp-precision] cover depth proportionate to
the claim, visible assumptions, and technical precision.
[F1][pp-organization] already covers the hierarchy, stable targets, and descriptive
cross-references needed for first visits and later lookup.
[G1][pp-verifiability] covers the evidence and source locators.
Use the existing rules and distinguish them from this skill’s way of exercising them.

Keep the paired newcomer and expert review, navigation tasks, and claim-to-source audit
workflow here.
Existing Practical Prose already covers verifying locators and claim-level
evidence. Consider a worked example for Practical Prose’s guide or Purpose audit if
pilots in two genres show a failure that its existing instructions miss.
Bring the baseline, revised process, independently observed difference, and example.
Apply Practical Prose to the proposed text and its rationale before opening any upstream
PR. Existing coverage alone calls for a reference.

#### Proposed Practical Prose Additions

Pilot two small additions to existing workflows.
Before proposing either upstream, show the failure and the effect of the added
instruction in two genres, such as an explainer and a decision memo.
Retain the prompt, source passage, initial answer, revision, and retest.
If the existing instruction produces the same result, keep the example in this skill.
Neither proposal requires a new scoring dimension.

| Proposed upstream destination | Before | After |
| --- | --- | --- |
| A worked reader-task test in [Writing Practical Guides][pp-guides], linked from the checklist’s Purpose audit | P1.2 already tests skim recovery, the metrics suggest a timed skim, and the guide maps entry scenarios. A reader can repeat the headline while misapplying its boundary. | Give the reader an unfamiliar case without hints. Record their answer and the passage they used. A revised explanation passes when a fresh attempt applies the boundary correctly and traces it to the text. |
| A claim-audit example in the [full-edit shortcut][pp-full-edit], linked from the checklist | G1.3–4 and G2.1–4 already require traceable, faithful claims. The existing fresh-context audit can still inherit a writer’s verdict that a reported result was independently reproduced. | Present the claim and evidence without the prior verdict. Have the reviewer record who performed which check and under what conditions, then reconcile the two judgments. A seeded attribution error is caught while an accurately attributed control is retained. |

The initial editorial review found that a new-case task detected missing decision rules
in both genres after the draft passed a headline skim.
Carry this optional example forward through [Practical Prose #41][pp-reader-pr]. The
existing claim audit caught both seeded attribution errors and retained both accurate
controls. Keep verdict withholding in the skill pending evidence of an additional
benefit. The companion review records the cases and limits.

The skill owns the evidence-status vocabulary, record fields, and staged reviewer
handoff. Practical Prose can use ordinary prose examples.
KPress owns accessible navigation and print behavior.
Softschema owns generic structural validation.
Both the meaning of a claim and the interpretation of a reader’s answer require
judgment.

Reproduce a generic gap against the pinned dependency and check upstream first.
Keep a minimal integration workaround when needed.
Track the owning repo and reproduction, make the upstream change on its own branch with
a regression case, then update the skill and reference projects to the fixed revision.
Remove the workaround after the affected consumer passes its own integration checks on
the fixed pin. Use the same pattern for proposals to generalize guidance or schema
behavior. Ownership identifies where a fix belongs.
Publication and repository mutations follow the authorization for the run.

### Standalone Skill Repository

Use `jlevy/ultimate-explainer-skill` once the owner creates it.
Use one portable Agent Skills bundle and a small maintainer area, following the
[Agent Skills specification][agent-skills] and the tbd *Agent Skills and CLI Integration
Patterns* guideline.
Practical Prose is a distribution precedent for a discoverable `skills/` folder serving
more than one agent.
[Practical Prose skill installation][pp-skill-install]

~~~text
ultimate-explainer-skill/
├── README.md
├── LICENSE
├── AGENTS.md
├── docs/
│   └── ultimate-explainer-skill-design.md
├── skills/
│   └── ultimate-explainer/
│       ├── SKILL.md
│       ├── references/
│       └── assets/            # used templates and explainer-specific schemas
└── tests/
    ├── fixtures/
    └── ...                    # validators and pilot checks run by maintainers
~~~

Copy the reviewed skill blocks into `skills/ultimate-explainer/` with the named relative
paths. Keep one canonical copy.
A project installs that directory into its native skill location.
The separate local Phase 1 mirrors are staging.
Keep `SKILL.md` an orientation map and put procedures behind direct recipe links.
Keep package-essential material within the skill directory.
Add packaged scripts only for a demonstrated deterministic check or transformation, with
fixture coverage. Put integration-only checks and synthetic fixtures in the maintainer
area. Keep public reference editions with their source hosts.

#### Installation and Updates

- **Baseline installation.** Use a reviewed release tag or exact commit.
  Download the tag’s source archive or clone that revision.
  Stage the whole `skills/ultimate-explainer/` directory with its resources, then place
  it in the target skill location as a unit.
  For project installation, use `.agents/skills/ultimate-explainer/` for Codex or
  `.claude/skills/ultimate-explainer/` for Claude Code.
  Open a fresh session to verify discovery and invoke the skill by name.
  This path has no npm or Python installation prerequisite.
  Project scope is the default.
  Inspect any existing same-name installation first, keep a previous owned directory
  recoverable during replacement, and preserve any user-modified copy.
  Document user scope only when tested, including host precedence and collisions.
- **Optional cross-agent installer.** Test the same tagged directory using the locally
  installed, reviewed [skills CLI][skills-cli]. Publish the verified command for that
  tag after its discovery smoke check passes.
  If the README offers a one-shot installer runner, use the exact reviewed installer
  version and immutable skill revision under the tbd acquisition guidance.
  Keep manual installation as the reference path.
  Add no custom installer or package registry to the first release.
- **Dependencies by recipe.** Reading, writing, and review load from the portable
  bundle. Read locally installed Practical Prose guidance when available and follow its
  authoritative references for a deeper pass.
  Prefer compatible project-installed commands for Softschema validation, Practical
  Prose metrics and KPress builds.
  Use a reviewed exact fallback only in a recipe that needs it.
  Record tool versions and source pins in the run manifest.
  KPress, browser and PDF tooling are prerequisites only for the edition checks that
  need them. Report missing capabilities and deliver the remaining selected work.
- **Release.** Verify the Practical Prose license split and source provenance before
  distributing. Tag the installed and tested commit as `v0.1.0` once v1 acceptance
  passes. GitHub’s tagged source archive is adequate for the first release.
  Publish a short release note with features, verified host paths, supported recipe/tool
  combinations, and the exact tag.
  Test an upgrade to the new pin and the route back to the prior tested pin once a prior
  release exists.

#### Repository Bring-up

1. Start from the repository created by the owner.
   Initialize a minimal default branch with the README, license, short contributor
   `AGENTS.md`, and [durable design reference](#durable-design-reference).
   Keep maintainer workflow instructions outside the installable directory.
   Set up tbd for tracking because this is an owned repo.
   Keep generated tbd and editorial tooling skills separate from the public package.
2. Copy the exact reviewed skill to its canonical path, including the structured
   contracts once implemented.
   Verify the installed bundle from outside the repository.
   Do not require sibling checkouts or maintainer tools for entry-point discovery or
   recipe reading.
3. Add deterministic checks for the package’s Agent Skills frontmatter and structure,
   relative links and anchors, exact reviewed-copy parity at migration, package
   boundaries, schema validation, and formatting.
   Check the bundle’s complete file set, including acceptance of a fresh installation
   and rejection of a partial bundle with a missing reference.
   Exercise a full request, reader-only review, glossary-only, technical-review-only,
   render-only, and rerun requests.
   Exercise narrow requests that should use an existing smaller skill.
   Report realistic positive and negative outcomes from clean Codex and Claude Code
   profiles. Record unavailable hosts as unverified.
4. Add one small self-contained paper workflow fixture and run the planned source,
   review, and edition checks.
   Use the existing Paper 1 and the second pilot as separate adoption validation.
   Only promote the reviewed commit after confirming the clean install, source refresh,
   working local editions, and the review loop.
   Repository creation, public visibility, release, and optional GitHub Pages deployment
   follow the user’s authorization.

The README should lead with what the skill produces, the verified install path and a
quick invocation. Use this invocation once the package is installed:

> Use Ultimate Explainer on this paper.
> Assume I know general mathematics but none of this field’s terminology.
> Build the first-principles explainer and cited glossary, run the full adversarial
> review, and give me local HTML, Markdown, and PDF. Keep publication local.

Add a glossary-only invocation and a rerun example that identifies the prior edition and
the new source. State which capabilities need optional tools, link the packaged entry
point and the upstream owners, and show how to confirm the installed revision.
Apply the Common Doc Guidelines to the README, contributor guide, and package
references.

#### Licensing

Use the [Practical Prose license setup][pp-license]. Put both terms and their scope in
the root LICENSE. Project-owned functional code, tooling, schemas, fixtures, and tests
use MIT. Project-owned editorial content, including the prose in the skill and its
recipes, uses CC BY 4.0. Use the same split for contributions.
Keep source attribution and applicable notices for reused material, and tell users where
to find the terms for the installed bundle.

#### Durable Design Reference

Write `docs/ultimate-explainer-skill-design.md` in the new repo and link it from the
README. Condense the full plan into a design reference that can be updated as the skill
evolves. Cover the reader and input model, default and selected recipes, editorial and
verification gates, record contracts and revision invalidation, web and print
publication, packaging and validation, and upstream ownership.
Include an overview of the data flow and link directly to the package’s recipe files,
implemented schemas, and test entry points for details.
Keep the decisions about source trust, private records, open FAQ states, safe
replacement of editions, and authorized publication visible.

Use the [plan][thinking-plan-pr] and its editorial review for provenance.
Describe shipped behavior, current limits, and reasons for enduring decisions.
Leave dated work orders and progress in tbd, PRs, or release notes.
Verify coverage against the full plan when bringing the repo up, then maintain this
document with changes to the architecture or public behavior.

### Guidance to Upstream Into KPress

KPress already has a `using-kpress` skill for host integration.
Use it as the place to route agents to shipped renderer and publishing procedures.
Keep the entry point short.
Link or package procedure-sized references where the installed skill needs them.
Use existing runbooks and examples as the source of truth.
If the KPress skill needs offline references, assemble the relevant reviewed subset from
those sources during packaging and check it for drift.
[Using KPress][kpress-skill] · [Static publish runbook][kpress-publish-runbook] ·
[Host integration][kpress-host-integration]

| Keep in the Ultimate Explainer skill | Candidate for the KPress skill |
| --- | --- |
| Choose the views, narrative hierarchy, evidence crosswalk, glossary content, and human-review policy. | Choose standalone versus host-wrapped rendering, configure the typed API and public design seams, and select the appropriate asset/output mode. |
| Request edition features and state what makes the reader’s bundle correct. | Provide a recipe for emitting HTML and PDF from the same source, preserving links, checking subpath URLs and print output, and troubleshooting overflow or asset failures. |
| Carry the adopter’s tested KPress pin, Squares-derived publication choices, and downstream acceptance checklist. | Provide generic clean-project upgrade and compatibility checks against a package release or exact source pin. Keep KPress CI on KPress-owned fixtures. |
| Keep the glossary data, term and citation policy, authoring dialect, and adoption decisions. | Document structural blocks, definitions, and optional asset behavior as the corresponding features ship. Link [KPress #93][kpress-structural-plan] as design work until then. |

First inventory the existing `using-kpress` skill and runbooks against the local-edition
recipe. Send any missing host-neutral guidance to KPress in its own docs or skill PR.
Smoke-test the packaged skill outside the KPress checkout with both a standalone publish
job and an embedded host before replacing equivalent directions here with links.
Keep host-specific implementation and downstream upgrade validation in the adopter.
The first Ultimate Explainer release can use the current tested KPress public contracts
while shared features are still under review.

## Implementation Plan

### Phase 1. Evidence and Editorial Workflow

- [ ] Copy the reviewed blocks to their named paths and compare contents before
  packaging. Exercise the full sequence, two partial requests, and nearby requests that
  only need a smaller skill.
  Apply Common Doc and Practical Prose to the skill and recipe descriptions as well as
  to the generated documents.
- [ ] Define evidence and glossary contracts, validation, and a resumable run manifest.
  Exercise extraction and evidence checks on a pinned Paper 1 slice.
  Add a software-only fixture, a Lean-only fixture, and the clarification register and
  publication checks.
- [ ] Exercise the revision recipe first with changed editorial guidance and then with a
  changed source. Verify that stale checks are invalidated and that any reused result has
  recorded evidence of equivalence.
- [ ] Write the first draft and run structural and adversarial review, including a
  separate final citation and cross-reference audit.
  Retain the outline, first findings, claim and source locators, and retest results.
  Exercise the controls below before automating any handoff.

### Phase 2. Publishing and Companion Views

- [ ] Adapt the Paper 1 reader and Squares profile to a reusable KPress build.
  Generate web, Markdown, PDF, and data from the same inputs.
- [ ] Generate the glossary, FAQ, review navigation, and evidence crosswalk.
  Compare visual formats for the pilot’s teaching tasks.
  Record the chosen number, formats, and static equivalents.
  Respect the requested level of user involvement.
- [ ] Verify the rendered profile and route reusable gaps to their owning repos.
- [ ] Exercise the optional GitHub Pages recipe against a local staging artifact at a
  project base path. Deploy a pilot only when authorized.

### Phase 3. Pilot and Rollout

- [ ] Rebuild a complete Paper 1 package as the regression case.
  Run the full workflow on a second technical work outside that subject, ideally
  PDF-first and without formal proof artifacts, to test extraction and crosswalk
  adaptation.
- [ ] Run independent forward tests where authorized and compare the Practical Prose
  assessments and reader outcomes against the acceptance criteria.
- [ ] Bring up the standalone repository and validate the same portable package in clean
  project installations.
  Remove example-specific assumptions, verify the pinned install instructions, and
  prepare the tagged release after its gates pass.

## Testing Strategy

| Gate | Observable acceptance |
| --- | --- |
| Source fidelity | Inventory accounts for all supplied items. Check representative and all central equations, tables, figures, citations, and locators against the pinned source. A seeded OCR or equation defect is surfaced with its locator. |
| Evidence and contracts | Payload checks ran and passed. A bad URL target ID, duplicate ID, missing definition citation, or unsupported claim-to-evidence jump is detected by the appropriate structural, cross-record, or reviewer check. |
| Glossary definitions | The checker rejects missing or extra bold spans and misformatted displayed alternates. The reviewer reads the sentence without the heading, confirms the cited sense and scope, checks for circularity, and records any deliberate exception. Full entries, print, and previews preserve the same sentence and emphasis. |
| Repository inputs | A software-only fixture traces a public entry point to a caller-visible result. The source map distinguishes two same-named symbols, detects an out-of-date guide, and scopes test evidence to the case exercised. If execution is unavailable, the result remains source-inspected. |
| Lean verification and correspondence | A Lean-only fixture locates a theorem outside the default target, records a transitive `sorryAx` and a custom axiom, and shows that a checked statement can be weaker than the proposed explanation. A separate native-evaluation case names the additional reliance on compiled evaluation. A revision changes a declaration and an assumption and triggers dependent rechecks. |
| Clarification and release checks | Ask one targeted question for a blocking item, continue work on an optional review item, and resume without repeating the pending question. Record the answer and rechecks before retiring the note. Seed private text in the question and reply. Check HTML, PDF, Markdown, search data, and downloadable records for leaks, and verify the approved note beside the affected claim. A run with no public gap adds no assets or requests. |
| Adversarial review | Seed three independent failures in one draft: an undefined term needed to follow the example, an incorrect computed result, and an unrelated section nested under speculation. Each pass records its finding at first use or evidence. Fix all three, run a comparable new case, and verify that a nearby correct claim holds. Include one optional background reference, with a locator and an explanation of its relevance at the point of use. A review-only run preserves the draft. |
| Portable skill package | Install the exact tag or commit into clean Codex and Claude Code project locations without the source checkout. From each, discover the skill, follow all relative recipe links, and exercise a selected recipe without installing KPress. Missing edition tools leave the editorial recipe usable. |
| FAQ selection, evidence, and status | A full request includes FAQ, an opt-out omits its route and downloads, and an FAQ-only request uses an existing draft. Seed a basic meaning question and a technical confusion. Verify a supported answer, a visible incomplete answer, an active check in progress, and a clarification gap in HTML and Markdown, and in PDF if selected. Private clarification text and IDs never reach any public output. Recheck an item after a source change and keep its anchor while correcting the answer or status. |
| Reader and author tasks | A newcomer can explain the worked example and distinguish the result from its assumptions. An expert can jump straight to the exact result, verify an essential step, and find its evidence and scope. The author can act on a located substantive finding. |
| Final citation and cross-reference audit | Given a corrected draft, detect a material uncited claim, a resolving citation that supports only a weaker statement, a stale internal target, and a link that wrongly treats a Lean import as a proof dependency. Include a software or data counterpart that exercises only part of the claimed behavior. Retain an accurately labeled partial match and mark unavailable external evidence. Recheck the selected HTML, Markdown, and PDF targets after editorial changes. |
| Parallel citation validation | Batch a small set of records by pinned source revision. A validator can issue a located result per claim or navigation target without reading the whole draft. A link linter accepts a resolving URL, and a semantic reviewer still rejects the claim that its passage does not support. When one locator or revision changes, recheck only the affected records and preserve the rest. |
| Transfer from the Squares cases | On first landing, a reader can state the scoped result and reach clearly named broader context in the main paper. Moving substantial background to a supplement requires the operator’s approval unless the brief already authorizes it. In a multipart fixture, a reader entering a later part can find a local recap and the full derivation. A caption that uses an unexplained symbol and a repeated figure value that drifts from its evidence are detected. A retained-output join cannot be reported as a fresh rerun. A finite check with the expected count but a missing case and a duplicate fails the coverage check. |
| First visit and return navigation | From the opening, a first-time reader finds the teaching path and an expert finds the exact statement directly. From contents or a saved deep link, a returning reader recovers the intended definition, result, example, or check in context. Verify stable targets, descriptive labels, and the outline in the selected editions. |
| Paired newcomer and expert reads | Seed a correct worked example and an overbroad general claim that omits a necessary condition. The newcomer can reach the prerequisite and explain the corrected example. The expert retains the example and flags the condition with a source locator or counterexample. Both trace the same claim to the same scoped statement and evidence. Reporting preserves whether a model or an independent specialist did the review. |
| Recipe selection | A paper-only run needs no repository or clarification records. Given adequate inputs, a glossary-only request produces the cited glossary and its records. A render-only request reuses the supplied prose. A full local run completes without creating an external release. |
| Revision | New guidance at the same source revision updates only affected outputs and checks. In a new source revision, a moved citation, changed assumption, renamed term, and removed claim trigger the appropriate dependent rechecks. Publishable views have no stale support, and a failed rebuild leaves the prior bundle usable. |
| Structure and reasoning | A reviewer reading the outline alone distinguishes factual context, construction, checks, and speculative implications. A seeded flat outline and an observation-to-implication leap each produce a located finding. Central claims have ordered rungs and specific support or stated assumptions. |
| Visual judgment and intake | Select and order candidate figures by the inference they help readers make. Follow delegated, guided, or sign-off preferences. Pose the same reader question to the web, print, and offline or no-script figure and recover the same answer. Verify small-phone layout and web themes, non-color cues, caption page breaks, and PDF source links. |
| Publishing | Web and PDF share the same edition and source. Tabs, deep links, downloads, preview dismissal, and return links work. Check phone and wide desktop, both themes, long terms, no-script fallback, and full PDF pages for overflow, legibility, and clickable links. |
| Optional feature cost | With a feature enabled elsewhere in the project, an unused page adds zero bytes or requests for it. A page that uses the feature receives its required support. KPress owns the minimal fixtures, and consumers check their own upgrade pins. |
| Repeatability | Rebuild from clean pinned inputs with a manifest. Missing sources or failed checks are reported. A failed rerun leaves the last complete bundle usable. |

## Rollout Plan

1. Keep the implementation plan and editorial review together in
   [Thinking #9][thinking-plan-pr]. Use Thinking’s reference edition and the existing
   local Phase 1 package for staging.
2. Send justified reusable changes to their owning projects in separate PRs.
   Reuse KPress #89 for mobile footnote behavior and Practical Prose #41 for the reader
   test. The Ojoshe upgrade runs as a separate downstream adoption.
3. Bring up and release the [standalone skill repository](#standalone-skill-repository)
   from the reviewed copy.
   Use the [implementation handoff](handoff-2026-12-01-ultimate-explainer-skill.md) for
   the first repository session.
   Validate the canonical package with the two pilots and record which upstream
   revisions it adopts.

Keep the default run local.
When publication is authorized, stage the exact checked bundle, verify the live HTML and
downloads, and record the deployed revision.
Shared tool improvements follow their own release paths.

## Open Questions

- Which second input tests the largest portability risk with the least bespoke setup?
  The default is a PDF-first methods or engineering paper with code or data and no Lean
  proof.
- Which ingestion limits should v1 promise for scanned tables and equations?
  Start with clearly reported gaps and manual spot checks until the pilot evidence
  supports a stronger claim.
- Which publishing hooks are already available on a tested KPress pin, and which
  preview, return-navigation, or PDF behavior needs an upstream change?
  Inventory current support before porting local code.

## Implementation-Ready Skill Copy

The blocks below specify the full skill and recipe prose.
Copy each block to the named file.
Use the exact descriptions for discovery and routing.
When an implementation discovery calls for a change in the copy, revise and review it
here before carrying it to the skill.
Scripts, schemas, build assets, and test fixtures are implementation work.

### `SKILL.md`

~~~markdown
---
name: ultimate-explainer
description: Explain, adversarially review, or revise a technical paper, codebase, or Lean project. Use the full workflow or select a recipe for reader, correctness, presentation, or citation and cross-reference review, source and prior work, an FAQ, a cited glossary, proofs and code crosswalks, visuals, or web and PDF editions.
---
# Ultimate Explainer

Help the reader understand the problem, follow the work’s main argument, and check what
the evidence supports.
Identify the intended reader, the source revision, and the requested outputs.
Give newcomers the prerequisites in time and give experts direct routes to the formal
claims, assumptions, derivations, and evidence.
Use the reader’s stated background when choosing what the main path develops.
Provide a route to learn each prerequisite the central argument assumes, and keep its
exact technical content easy to find on first visit or return.

## Select Recipes

Follow the user’s selection.
For a full new explainer, recommend steps 1–6, including the FAQ unless the user opts
out. An FAQ can also be requested on its own.
Open only the recipe references needed for the run.
Reuse existing outputs after checking their versions and relevance.
When an essential input is missing, tell the user what the available evidence supports
and which requested output is partial.

| Order | Recipe | Use it to |
| --- | --- | --- |
| 1 | [Prepare Sources](references/prepare-sources.md) | Make the source material readable and traceable, including repository source maps. |
| 2 | [Research Context and Evidence](references/research-context-and-evidence.md) | Explain prior work and match central claims to evidence. |
| 3 | [Write the Explainer](references/write-the-explainer.md) | Build a first-principles paper around the problem, mechanism, and result. |
| 4a | [Build a Glossary](references/build-a-glossary.md) | Define domain terms in context and link to their sources. |
| 4b | [Build a Crosswalk](references/build-a-crosswalk.md) | Map claims to source passages, code, proofs, or experiments. |
| 4c | [Explain Visually](references/explain-visually.md) | Compare graphic formats and choose how many the teaching tasks need. |
| 4d | [Build an FAQ](references/build-an-faq.md) | Answer first-read and technical questions and mark gaps explicitly. |
| 5a | [Review Technical Claims](references/review-technical-claims.md) | Check the original or draft and give the author actionable findings. |
| 5b | [Review Structure](references/review-structure.md) | Check the outline, reader tasks, and ladder of inference before production. |
| 5c | [Improve by Adversarial Review](references/improve-by-adversarial-review.md) | Review the draft as a newcomer, correctness auditor, presentation reviewer, or citation and cross-reference auditor. Repair and retest findings in scope. |
| 5d | [Edit and Evaluate](references/edit-and-evaluate.md) | Improve prose and check how well it serves the intended reader. |
| 6 | [Build Local Editions](references/build-local-editions.md) | Package the selected views as HTML, PDF, Markdown, and data downloads. |
| Optional | [Publish to GitHub Pages](references/publish-to-github-pages.md) | Stage or publish a checked bundle at an authorized destination. |
| Return | [Revise an Explainer](references/revise-an-explainer.md) | Apply new guidance or a new source revision and reconcile earlier checks. |

For a codebase or Lean project, use [Read a Repository](references/read-a-repository.md)
with source preparation.
Use [Track Clarifications](references/track-clarifications.md) when an unresolved
question could change the explanation.

A technical review of the original can run alongside drafting.
Develop companion views in parallel once their inputs are stable.
Use the first-reader findings to refine the FAQ before the final citation audit.
Ask about involvement in visual choices at intake when preferences are missing.
Run adversarial review on the first coherent draft before building editions.
Reuse independent technical and structural review results when they cover the same
snapshot and scope. If the user requests one review pass, run that pass and report its
scope. Rerun affected checks after revisions.
Keep editions local by default.
A live release requires the user’s authorization for the destination and files.

## Carry Evidence Across Recipes

Use the [evidence and run records](references/evidence-and-run-records.md) to keep
citations, definitions, findings, crosswalks, and editions in sync.
Attribute claims to the original or to the explainer.
Give each significant inference its own warrant.
Report what was checked, by whom, and at what source revision.

When delegation is available and authorized, assign authoring and independent review to
different agents. Use a strong available model for relevance and substantive writing.
Give a reviewer the claim and evidence before disclosing the writer’s verdict.
Name the actual review method in the result.

## Deliver the Requested Work

Apply
[Common Doc Guidelines](https://github.com/jlevy/practical-prose/blob/main/docs/common-doc-guidelines.md)
to every durable document you author and the relevant
[Practical Prose guidelines](https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md)
according to its purpose and reader.
Use the host’s formatter and check the selected editions against the authored source.

Link the requested outputs, say what you verified, and identify material open findings
or unavailable sources.
Report the relevant source revision and edition.
Use the repository’s normal release process for any authorized publication.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/prepare-sources.md`

~~~markdown
# Prepare Sources

Use this recipe when source material needs conversion, cleanup, or an accessible working
copy. Start with the originals, repository revisions, URLs, or a supplied inventory.
If the primary input is a codebase or Lean project, use
[Read a Repository](read-a-repository.md) to select and map the relevant source files.

1. Inventory supplied items and the linked resources needed for this task.
   Record originals or stable pointers with document identity, revision or access date,
   and checksum when available.
   Keep access failures in the inventory.
2. Use native Markdown, HTML, TeX, or source files when available.
   Use layout-aware extraction for PDF and OCR for scanned pages.
   Preserve headings, reading order, numbering, equations, tables, figures, captions,
   links, and note targets.
   Keep page, section, or source anchors so readers can recover the original.
3. Compare the central passages and representative fragile material with the original.
   Flag unreadable text, missing resources, moved captions, and uncertain symbols at
   their locators. Keep normalization edits distinct from editorial interpretation.

Deliver accessible source material, the inventory, and a report of extraction or
inspection checks and gaps.
Use normalized Markdown for documents and a Markdown source map for a repository.
Link to the originals.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/read-a-repository.md`

~~~markdown
# Read a Repository

Use this profile when readers want to understand what a codebase does or what a Lean
project establishes.
Start with the behavior or result the reader wants to understand.

1. Identify the revision, component, and public entry point or central declaration.
   Record relevant local edits and untracked inputs in the snapshot.
   Record the applicable project instructions, toolchain, dependency lock or manifest,
   target, and configuration.
   Preserve the source files as primary evidence.
2. Write a source map for the selected path.
   Cite the revision, path, and qualified symbol.
   Add a signature or source span when a name is ambiguous.
   Mark generated and external code at the boundary.
   Link scope-defining documentation and tests.
3. For software, follow one representative input through the entry point, state changes,
   output, and relevant failure path.
   Attribute intended behavior to the specification, implemented behavior to the code,
   and observed behavior to a recorded run with that input.
   Label a hand-worked trace.
   Give the reader a diagram or table when execution order, data flow, or dependencies
   are hard to follow in prose.
4. For Lean, cite each central declaration by module and fully qualified name.
   Give the exact statement and unpack its binders, hypotheses, typeclass assumptions,
   and conclusion. Connect the proof’s material steps to definitions and lemmas.
   Distinguish imports, observed proof dependencies, and correspondences proposed by the
   explainer. Compare the formal statement with the prose claim in both directions.
   Record stronger hypotheses, weaker conclusions, and claims with no identified
   counterpart.
5. Inspect build instructions before using them.
   Run project code or build hooks only in an authorized, isolated environment.
   Record the working directory, command, inputs, target, effective toolchain and
   dependency revisions, outcome, and relevant diagnostics.
   In Lean, record the requested toolchain and the effective Lean and Lake versions.
   Use the same execution boundary for editor integrations and interactive queries as
   for builds. Check the specific module or target and retain `#print axioms` output for
   each central declaration checked.
   Report standard logical axioms, additional assumptions, dependence on native
   evaluation, and direct or transitive `sorryAx` by declaration.
   Interpret native-evaluation axioms using the checked toolchain’s documentation and
   state the reliance on compiled evaluation.
   If a check cannot run, give the reason and continue with source inspection.
   [Validating a Lean proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)
   ·
   [Lake reference](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/)

Deliver the source map, the representative trace or proof map, and the available check
records. Cite what each check establishes at the recorded revision.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/track-clarifications.md`

~~~markdown
# Track Clarifications

Use this reference when a gap could change the explanation.
Start with the affected claim, the decision it changes, and the evidence already
checked.

1. Investigate questions the available sources can answer.
   In the working register, mark a missing fact or preference as `clarification-needed`,
   an interpretive or technical judgment for an author or reviewer as `review-needed`,
   further evidence as `research-needed`, and an unavailable check as `check-blocked`.
2. Ask the user the smallest question that would change the result.
   Ask promptly when the answer controls the next meaningful step.
   Group independent questions when that saves an interruption, and say what each answer
   changes. Record the sent question and its snapshot so a resumed run can avoid asking
   it again. Continue unaffected work.
   Write the narrower claim where it is supported.
   Hold the affected claim, recipe, or release only when its acceptance condition
   requires an answer or check.
3. Keep an author-facing list by state and passage.
   Preserve item IDs across revisions, attach answers or new evidence, and recheck the
   dependent claims and views before resolving an item.
   Record when to revisit a deferred item, and reopen an item when a changed dependency
   invalidates its resolution.
4. Keep the working register and responses private.
   For a gap readers need to understand the published passage, write a separate reader
   note and include it in the release approval.
   Give the supported result and its outstanding limit.
   Place the note beside the passage using plain Markdown, such as
   `> **Under construction.** …`, and carry the same text into HTML and PDF. Remove or
   revise the note after rechecking the passage.

Deliver the checked list when the user asks for it or the run identifies a material gap.
Verify that public pages, print, Markdown, search data, and downloads contain only
approved reader notes.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/research-context-and-evidence.md`

~~~markdown
# Research Context and Evidence

Use this recipe to place the work in context or assemble evidence for its claims.
Start with the source, a research question, and a scope or cutoff that fits the task.

1. Record the source’s cited works.
   Follow important citations backward and forward and search for adjacent approaches,
   standard references, and credible counterevidence.
   Record the queries or selection rationale.
   Mark which candidates you read and which you could not access.
2. For each material predecessor, explain the problem, the reason for its approach, and
   its result in plain language.
   State what the current work inherits, changes, or leaves unresolved.
   Cite the primary passage and record why the source matters.
   For a material continuation, break down the differences by ingredient.
   Distinguish inherited method, new inputs or parameters, new use in a stated domain,
   and a new result. Give bounded priority claims the search scope and date.
   Where several changes were made together, attribute a gain to one change only when
   the evidence isolates it.
3. Match each central claim to the strongest available evidence and note its limits.
   Ask a strong reviewer, when available, to identify missing relevant lines of work and
   challenge weak comparisons.
   Keep unresolved coverage or priority questions visible.
   When credit or evidence differs along a workflow, map each stage to its input,
   operation, and output.
   Credit the seed, discovery, refinement, and verification at the stage supported by
   the records. Record whether a result was reported, replayed, or adopted under a
   project policy. Adoption describes a decision with its own criteria.

Deliver a cited account of the relevant work and the source and claim records.
A source’s relevance, a claim’s evidence status, and novelty judgments have separate
entries.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/write-the-explainer.md`

~~~markdown
# Write the Explainer

Use this recipe when a reader needs to understand a technical work in depth.
Start with the source and evidence for its central claims.
Adapt this outline to the intended reader and the work’s argument.

1. **Motivation and result.** Open with the immediate problem and why it matters.
   State the main result or mechanism, its scope, and the assumptions needed to read it
   correctly. Show the object, a small example, or a roadmap when it helps.
   Give an expert a direct path to the exact statement and evidence.
2. **The larger problem.** For an advanced work, step back in distinct sections when
   readers need the broader question, foundations, or history.
   Explain what the wider field is trying to establish, where the work belongs, and the
   relevant precedents.
   Name those sections for the subject and introduce terms before the argument depends
   on them. A brief introductory definition can lead to a full explanation here.
   Then return to the result with the necessary tools in place.
3. **Mechanism or argument.** Lead with a worked example, then develop the general case.
   Preserve the indispensable steps, identify simplifications in the example, and cite
   where the original establishes each central result.
   If a smaller, genuine result exposes the mechanism, consider taking it through the
   complete argument before the full result.
   Name the shared step, the new work or evidence the full result needs, and whether the
   teaching case is a premise, antecedent, or illustration.
4. **Checks, limits, and implications.** Explain what has been proved, measured,
   reproduced, or reported.
   State credible objections, unresolved premises, and which proposed implications still
   need evidence.

Use the result-first opening and the step back to wider context as a default for
advanced documents. Change the order when the reader needs a minimal prerequisite to
understand the result or the brief calls for a different reading path.
The opening answers what this work did.
Give the background sections the work of explaining the broader question.

Keep the main reading path self-contained.
Keep the needed background in the paper by default.
If the background is unusually extensive, propose what would move, where it would live,
and what a first-time reader would still get in the paper.
Get the operator’s approval before moving it unless the brief already authorizes that
layout.
Keep the context and reasoning needed to follow the argument in the main path and
link to the expanded treatment at the point of use.

Give a newcomer enough context to follow a worked example and recover the argument.
Give an expert named statements and direct links to precise assumptions, notation,
derivations, counterexamples, and evidence.
Use the same definitions and claim boundaries at both depths.
Elaborate technical details can live in a linked appendix or companion view when the
main path still explains their role and keeps enough reasoning to evaluate the result.
Draw accurate analogies, state where they stop, and preserve the original’s technical
conditions and terminology where they matter.
Use direct links for named resources and claim-level citations for supporting evidence.
Carry every material hypothesis, caveat, and exact result through the detailed route.
Where a prerequisite remains outside the main text, link a teaching passage or a source
the reader can follow from the brief’s stated background.
Say what to learn there and where it is used.
Keep the main argument checkable from the edition.

Offer a short route at the opening to foundations and a direct route to the exact result
or method. Give sections specific headings and stable links so a returning reader can
find definitions, examples, proofs, and evidence from the relevant heading or companion
view. In a multipart series, make each entry point usable on its own.
Give each shared concept one home for the full derivation and recap only what the other
parts need, with a link to the defining section.
Deliver the Markdown draft and list the claims that still need review.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/build-a-glossary.md`

~~~markdown
# Build a Glossary

Use this recipe to define the terms a reader needs to follow a technical work.
Start with the source, explainer, or term list and the relevant source locators.

1. Collect unfamiliar terms, symbols, aliases, and similarly named concepts that affect
   the argument. Identify where each should first be defined in the prose.
2. Give each entry a stable ID, a short defining sentence in the relevant sense, and one
   or more precise citations.
   Make the full term a grammatical part of the sentence and bold it at its first
   appearance. Reserve boldface in the sentence for the term and its displayed
   alternates. Bold the entire parenthetical, including `or` for a synonym.
   A **closed cochain (or cocycle)** has zero coboundary.
   Write an initialism without `or`, as in **Harmonic Cochain Problem (HCP)**. Keep the
   citation and any notation, example, usage note, or related term with the full entry.
   Flag uncertain definitions for review.
   [Common Documentation Guidelines §5](https://github.com/jlevy/practical-prose/blob/main/docs/common-doc-guidelines.md#5-formatting)
   ·
   [Holloway’s definition style](https://www.holloway.com/g/editorial-style#elements-of-a-definition)
3. Generate the readable glossary from the records.
   Link useful mentions to their entries and check that the links resolve.
   Use the same defining sentence and emphasis in the full entry, print, and any
   preview. In a series, record the owner and anchor for shared concepts and map aliases
   or symbols that differ by part.
   Check first use in rendered headings, captions, tables, and prose.
   A roadmap may name a later concept if it explicitly points to the definition.
   Automate the check only for a small set of material terms or symbols with reliable
   matchers. Keep definitions in the prose where readers need them to understand the next
   step.

Deliver the cited glossary and validated term records.
Check that central terms have entries and aliases resolve correctly.
Use a Markdown check to reject missing or extra bold spans or misformatted displayed
alternates. Read each defining sentence with its heading hidden.
Check that it stands alone, that the cited source supports its scope and sense, and that
the definition avoids explaining the term with itself.
Record any deliberate editorial exception with the term ID and the reason.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/build-an-faq.md`

~~~markdown
# Build an FAQ

Include an FAQ in a full explainer unless the user opts out.
Run this recipe alone when asked.
Start with the reader brief, a coherent draft or existing source, the available evidence
records, and any questions from the explanatory and correctness passes.

1. Read as an intelligent reader seeing the subject for the first time.
   Collect the questions that affect their next step.
   Ask what problem the work tackles, what it establishes, why it matters, what it
   assumes, and where it stops.
   Add specific technical questions that address likely confusions between terms, cases,
   methods, or evidence.
   Use reader questions, review findings, and observed misunderstandings when available.
   Treat a model’s proposed questions as candidates.
2. Keep the questions that a reader can recognize and look up.
   Put foundations and scope first, then group technical questions by subject where a
   group helps navigation.
   Use plain question headings and stable IDs.
   Combine duplicates. Leave prerequisites essential to the main argument in the main
   text.
3. Begin each entry with the supported answer or a plain statement of what remains open.
   Explain the distinction and link to the exact explainer passage, glossary entry, or
   cited evidence. Preserve required assumptions and claim boundaries.
   Use the four statuses below.
   Show a text status beside every open question.
   Render the open labels as Incomplete, In progress, and Needs clarification.
   Use ordinary Markdown and the shared publication styles.
4. Send factual answers and technical distinctions through the correctness and citation
   audit. Check that a first-time reader can find the answer and that an expert can
   verify its scope. Move a central missing premise back to the main draft for repair.
   Use [Track Clarifications](track-clarifications.md) for consequential questions the
   available evidence cannot settle.
   Keep author exchanges, private IDs, and working notes out of the public artifact.
   Publish only approved reader-safe wording for an unresolved item.

| Status | When to use it |
| --- | --- |
| `answered` | The evidence supports the scoped answer. Link it to the explanation or source. |
| `incomplete` | Part of the question can be answered. Give that part and state what remains unanswered. |
| `in-progress` | A named check or piece of work is underway. State its scope and what a result could settle. |
| `needs-clarification` | The source or brief leaves a material issue ambiguous. State the ambiguity and what would clarify it. |

Deliver a reader-facing FAQ in Markdown and include it as a separate view when building
the selected editions.
Use the same navigation and reading styles as the Review.
An unresolved FAQ item does not establish a claim or satisfy a release gate for a
central defect. When a revision changes an answer or its supporting evidence, recheck it
and update the visible status while preserving the question’s link.
[Evidence and Run Records](evidence-and-run-records.md)

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/build-a-crosswalk.md`

~~~markdown
# Build a Crosswalk

Use this recipe when readers need to trace the correspondence between an argument and
another representation.
Start with a claim list and the available targets, such as theorem declarations, source
passages, tests, data, or experiments.

1. Give each claim a stable ID and its exact source locator.
   State the target’s assertion or behavior and its scope.
   Link directly to the target at the checked revision.
   For repository-only input, trace the explainer’s claim to its source and check
   without assuming a manuscript.
2. For each material correspondence, name the source and target levels and what the link
   asserts. An informal intuition may illustrate a precise result, a public interface may
   delegate to code, a theorem may formalize one part of a claim, and a test may
   reproduce behavior under stated inputs.
   Give each end a stable locator and record the relation, direction, assumptions, and
   checked revision. State full, partial, or missing coverage and whether the connection
   is explicit in the source or inferred.
   Explain the warrant for an inferred relation.
   Distinguish module imports from declaration-level proof dependence, implementation
   from a passing test, and measured evidence from a general guarantee.
   Report checks run and upstream results inspected separately.
3. Produce a table that can be read in either direction.
   Add filters or a dependency figure when they help readers find a relationship.
   Keep the static text or table usable in print and without scripts.

Deliver crosswalk records and a readable view.
If a few named links let readers trace all material relationships, use them directly.
Check reachability and meaning independently.
For a final audit, sample navigation in both directions as appropriate and confirm each
central claim-to-evidence edge at its declared granularity.
Record missing or ambiguous edges and preserve qualified partial matches.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/explain-visually.md`

~~~markdown
# Explain Visually

Use this recipe when a visual can help readers compare, trace, or test a specific idea.
Start with the reader’s task, the evidence, and the intended editions.

1. At intake ask, “How much input would you like on the visuals?”
   Offer “Choose for me,” “Use my preferences and choose,” or “Bring me a shortlist for
   sign-off.” Use any answer the brief already supplies.
   Ask only for preferences that could change the result, such as print-first reading,
   interactive examples, motion, existing assets, or a production limit.
   If preferences remain unspecified, continue with delegated selection and state the
   assumptions.
2. Write the question the reader can answer from each figure.
   Rank candidates by what their answer unlocks and put the more useful answer where it
   is first needed. Try aligned repeated inputs, a one-variable contrast, or a display of
   outcomes an average hides.
   Compare at least two plausible formats for each central visual idea.
   Use a simple table, annotated sketch, or sequence of stills as a baseline where it
   fits. Compare what the alternatives teach, what evidence or controls they require, and
   how they hold up in print.
   See [Visual Tools](visual-tools.md) for starting points and useful dependencies.
3. Propose the formats and total number of figures from the teaching tasks.
   Combine related ideas when the result stays readable.
   Drop ideas that prose or an existing figure already handles.
   Record each selected visual’s question, format, reason, evidence, and static
   equivalent. If the user asked for sign-off, show the shortlist before producing those
   items. Continue independent work while awaiting a decision.
4. Draw the static reasoning path first.
   Use aligned panels, labeled states, or a small table when a still alone would hide
   the comparison. Keep inputs, labels, results, figure number, caption, and sources
   consistent across editions.
   Add interaction to the same figure when readers need to vary a meaningful input or
   test a prediction. Use a representative state in the static version when it preserves
   the inference. Follow the host design system.
   Keep labels legible and within their containers.
   Use status words or another cue alongside color.
   Place captions beside the figure and state the conditions and limits of the example.
   Give interactions keyboard and touch paths and give animation a text or still-frame
   equivalent. Ask the figure’s reader question in the web edition, with scripts
   disabled, and in the PDF at reading width.
   Require the same central answer.
   If a figure carries a technical reduction, label what the transition preserves and
   what its counts or marks represent.
   Label magnified or illustrative settings and give the actual verified case where the
   distinction matters.
   Derive reused exact values in figures, captions, and prose from one pinned record
   where practical. Round at display time and check the emitted values against the
   record. If several papers share landmarks, consider reusing an orientation figure from
   the same data and changing the focal highlight.
   Say whether spacing encodes order or magnitude.
   Inspect the smallest supported phone width, both web themes, non-color cues, figure
   and caption page breaks, and source link annotations in PDF.

Deliver the selected visuals and their captions, text alternatives, editable source,
verified evidence, and any necessary fallback.
Use a tested toolchain with dependencies pinned to the project and load interactive code
only where it is used.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/visual-tools.md`

~~~markdown
# Visual Tools

Choose a tool after deciding what the reader needs to do.
Use the host’s visual tokens for typography, contrast, spacing, and semantic colors.
Match the figure to the content width in web and print.
Use labels the reader can read without tooltips or color alone.
Figures for the Squares profile use square frames.
Preserve behavior and meaning when adapting other examples to the project’s design
system.

| Reader task | Start with | Add a richer form when it helps |
| --- | --- | --- |
| Trace a transformation or compare a few states | Annotated stills or small multiples. Use reproducible vector or raster assets from one source. | Use an SVG diagram with browser controls or Canvas for a dense or continuously updated view. Squares’s movable square and mass readout show a question with a concrete control. |
| Check quantities, comparisons, or uncertainty | Matplotlib in the project’s locked Python environment. Export SVG or PDF where the edition supports it, plus a table or data download when exact values matter. | Add a browser plot when the reader must change inputs or explore more detail than a static view can carry. Bundle the selected module only on the relevant pages. |
| Follow relationships in a graph | Mermaid for a small flow or sequence. Use Graphviz `dot` for a directed layered graph, or `sfdp` for a large unlayered graph. Label edge types and give nodes stable IDs. | Use Cytoscape.js for a 2D network that needs selection, search, filtering, or focus on a neighborhood. Prefer a fixed or reproducible layout and pair it with a static graph or adjacency table. |
| Inspect spatial structure or densely connected neighborhoods | Compare a readable 2D view and focused subgraphs. | Test whether depth makes a particular relation easier to inspect. If it does, consider `3d-force-graph` with Three.js/WebGL. Add an anchored initial camera, a reset and focus action, node filtering, and a 2D projection or table. Explain what distance or depth means, if it encodes anything. |
| Compare totals inside a file or folder hierarchy | Use a sized tree or a sorted bar chart for exact comparison. Use `d3-hierarchy` for a squarified treemap when both nesting and part-to-whole size matter. | Borrow Metabrowser’s distinct bytes and file-count views, drill-down, consistent type colors, and bounded grouping of small cells into a remainder. Explain exclusions and reconcile subtotals to the companion table. |
| Follow a change over time | Use a timed storyboard or a small set of keyed frames. | Use an animation if timing, invariants, or coordinated motion are the teaching content. Choose an interactive when the reader needs to control the inputs. |

Use the project’s existing toolchain when it already supports the chosen approach.
For a small browser figure, start with native SVG or Canvas, ordinary HTML controls, and
a small per-figure JavaScript module.
Use type checking and an actual browser test when the interaction warrants them.
Keep data, layout configuration, render source, and exported assets reproducible.
Use a stable layout where repeated runs or changes between editions would otherwise
confuse comparisons.
Test screens, print, and offline or script-free fallbacks the reader will receive.
Compare the page’s bytes and requests with and without the optional feature.

[Squares interactive explainer](https://squaremath.org/papers/n11-lower-bounds-explainer.html)
·
[Matplotlib export backends](https://matplotlib.org/stable/users/explain/figure/backends.html)
· [Mermaid flowcharts](https://mermaid.js.org/syntax/flowchart.html) ·
[Graphviz layouts](https://graphviz.org/docs/layouts/) ·
[Cytoscape.js](https://js.cytoscape.org/) ·
[3D Force Graph](https://github.com/vasturiano/3d-force-graph) ·
[D3 treemap](https://d3js.org/d3-hierarchy/treemap) ·
[Metabrowser treemap layout](https://github.com/jlevy/metabrowser/blob/main/src/metabrowser/builtin_plugins/folder/treemap-layout.js)

## Plan a Mathematical Animation

Use a short scene plan before rendering.
For each scene, write the claim or question, the reference state, what visibly changes,
what stays fixed, and the frame or contrast the viewer should remember.
Give a viewer time to read equations.
Use consistent object identities and colors across states.
Keep an original visual design, narration, and examples.
3Blue1Brown’s linear transformations lesson is a useful example of anchoring motion to a
static reference grid.
[Linear transformations and matrices](https://www.3blue1brown.com/lessons/linear-transformations/)

Start new scripted scenes with Manim Community Edition in an isolated, locked Python
environment. Use release-specific installation instructions.
Its normal export uses PyAV. Install the needed TeX packages for equation rendering and
platform prerequisites for Cairo and Pango when the selected setup requires them.
Use FFmpeg separately for post-production tasks when needed.
Keep ManimGL available for a project that already uses its OpenGL renderer or authoring
workflow. Check the imports, scene API, and render requirements before adapting code
across engines.
[Manim Community installation](https://docs.manim.community/en/stable/installation.html)
· [ManimGL](https://github.com/3b1b/manim)

Adithya Kolavi’s MIT-licensed Manim Composer separates scene planning from rendering.
Its companion ManimCE and ManimGL skills cover the two engines’ distinct APIs.
Adapt the storyboard and preview practices above.
Before importing files into a project, review the source, use a pinned revision, retain
the required license notice, and validate examples against the selected release.
[Manim Composer](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/skills/manim-composer/SKILL.md)
·
[ManimCE guide](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/skills/manimce-best-practices/SKILL.md)
·
[ManimGL guide](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/skills/manimgl-best-practices/SKILL.md)
·
[MIT license](https://github.com/adithya-s-k/manim_skill/blob/cef045011722d285692e3381d12d4d637da56e18/LICENSE)

Render a low-cost preview and inspect representative frames before the delivery render.
Check that motion matches the stated transformation and that labels stay visible.
Deliver scene source, a playable clip with a poster, captions when it has narration, and
a transcript or description.
Load video on demand.
Include a frame strip or static diagram that carries the same argument in Markdown and
PDF.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/review-technical-claims.md`

~~~markdown
# Review Technical Claims

Use this recipe to check the original or explainer for substantive issues.
Start with an identified revision and its relevant evidence.
State the scope of the review.

1. Identify the central claims and the assumptions, quantitative examples, and
   comparisons they rely on.
   Assess the claims from the source and evidence before reading the writer’s verdict.
   Record your first judgment and its limits.
2. Check whether each cited passage supports the assertion at its stated strength.
   Reproduce central calculations or checks when feasible.
   Inspect exact statements and premises when the work relies on a formal proof or test.
   Try the strongest plausible counterexample or alternative interpretation.
   For a finite coverage claim, compare the expected and checked case identities and
   premise dependencies.
   Matching totals alone can hide omitted cases, duplicates, or circular reliance.
3. Read as a leading expert in the subject would.
   Ask whether the precise statements, derivations, evidence and placement in prior work
   make a satisfactory technical account.
   Check boundary cases, implicit assumptions, distinctions a simplified example may
   hide, and the strongest substantive objections.
   Check that an expert can reach the exact statement and its evidence directly.
   When available and authorized, ask an independent domain expert to perform or recheck
   this pass. Otherwise use a strong available model in a fresh context when possible,
   identify it as an expert-perspective model review, and flag points that warrant a
   qualified human reviewer.
   Record the scope and basis of the reviewer’s expertise.
4. Record findings with a locator, evidence, consequence, and suggested correction or
   test. Rank findings by consequence.
   Reconcile disagreements with the author or integration owner and retain credible
   unresolved objections.

If computation carries a central claim, list the premises or obligations and what
discharges each. Distinguish search or discovery, checks on retained files and their
joins, fresh replay of a component, and a full rerun where available.
Name the shared data, code or primitives, method and assumptions behind claims of
independence.
When feasible point to a small replay bundle with the scoped claim, inputs,
checker, reader-runnable command, prerequisites, and expected domain output as well as
exit status. Explain what it checks, what remains, and who produced it.
A bundle produced by the source authors enables an outside check.
Report independent confirmation only with evidence of the check and who performed it.

Deliver a critical review.
Distinguish checks you ran, upstream checks you inspected, and claims that remain
unverified. Changes to the original go to its author as findings unless editing that
source is in scope.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/review-structure.md`

~~~markdown
# Review Structure

Use this recipe on the first coherent draft and after any change to its outline or
central reasoning. Start with the intended reader, the draft headings, and the evidence
and claim records. A structural review can also be requested on its own.

1. Extract the outline.
   Name the reader’s question for each major part.
   Group related prerequisites, examples, and subclaims under the part they serve.
   Reorder sections so the concepts a reader needs arrive in time.
   Give headings specific names and use heading levels that reflect the relationships.
   Read just the headings and verify that the intended lesson is recoverable from them.
   [Practical Prose F1](https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#f1-organization)
2. Give factual context, the source’s claims, the construction or derivation, and its
   checks and limits clear homes.
   Use labeled subheads for interpretations, proposed applications, and speculation.
   Keep unresolved limitations attached to the findings they constrain.
   A short summary can state a scoped result and link people to the argument that
   supports it.
3. Trace each central inference in order from observation to judgment, then
   interpretation and implication.
   In the review, tag the rungs `[observed]`, `[judged]`, `[interpreted]`, and
   `[implied]`. Use separate sentences for separate rungs.
   Point to the evidence or warrant for each step and mark assumptions explicitly.
   A source reporting a claim is evidence that the source made it.
   Tests or derivations determine what the explainer can establish about the claim.
   Where a step lacks support, narrow the conclusion or record it as an open question or
   hypothesis. In polished prose preserve rung order and transitions in natural language.
   [Practical Prose R1](https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#r1-discipline)
4. Return an annotated outline and located findings ordered by consequence.
   If saving a separate report, use `review-structure-<slug>.md`. Recommend section
   moves or revised claim boundaries and identify which evidence or visual checks they
   affect. Apply changes within the requested scope.
   Recheck the heading hierarchy, material claims, citations, and figure captions after
   changes.

Record unresolved findings in the review and use
[Track Clarifications](track-clarifications.md) when an answer could change the
explanation. Verify discoverability in the web contents, Markdown headings, and PDF when
building editions.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/improve-by-adversarial-review.md`

~~~markdown
# Improve by Adversarial Review

Use this recipe for a full explainer or for any selected subset of its review passes on
an existing edition.
Start with an identifiable reading draft, its reader brief, and the current source and
evidence records. Respect review-only requests.
Record findings without editing the manuscript when the user asks only for review.

## Run the Review Passes

Give the explanatory and correctness reviewers the same draft and distinct tasks.
Reconcile their findings and revise the draft before the final citation and
cross-reference audit.
The expository presentation pass can run alongside that audit or after it.
Reopen affected citation and cross-reference checks when presentation edits move
targets, change a claim, or change its link or context.
When delegation is authorized, use independent reviewers and give the explanatory pass
to a strong available model such as Astra or Fable.
Otherwise, use separate contexts where available and record the actual method.
Classify simulated reader evidence as a model observation.
Withhold earlier verdicts until first findings are recorded.

1. **Explanatory quality.** Read the main path from the first paragraph to the final
   claim as a reader who is “100% intelligent and 100% ignorant” of the subject, with
   only the background named in the brief.
   Read figures, examples, and links when the text offers them.
   At each point of friction, capture the exact question in the reader’s voice, the
   first location where it arises, the prerequisite or connection missing there, and
   what the reader cannot understand or do as a result.
   Look for unexplained motivation, terms and notation first used without support, jumps
   between ideas or steps, examples without a takeaway, and unexplained assumptions or
   limits. Save each question before reading ahead.
   If it is answered later, record where and whether the reader needed it sooner.
   Pass recurring or consequential questions to [Build an FAQ](build-an-faq.md) if
   selected. Include first-visit questions and precise technical confusions.
   Repair missing prerequisites in the main reading path first.
   Ask for answers to a worked example or a comparable new case where applying a rule is
   the reader task.

2. **Correctness.** Follow [Review Technical Claims](review-technical-claims.md) against
   the original and the current draft.
   Independently check precise statements, assumptions, derivations, calculations,
   empirical scope, implementation or proof correspondence, and what each citation
   supports. Try plausible counterexamples.
   Mark evidence as inspected, reproduced, formally checked within a stated scope, or
   unresolved as applicable.
   Report every material error with evidence and consequence.
   Include the expert read specified by the technical recipe.
   An expert must be able to evaluate the precise treatment and a newcomer must be able
   to follow its reasoning.
   Apply the same claim boundaries and level of factual care in both paths.
   Editorial preferences belong to the other passes.

3. **Presentation.** Apply the
   [Common Doc Guidelines](https://github.com/jlevy/practical-prose/blob/main/docs/common-doc-guidelines.md)
   to every durable document written for the run.
   Apply the relevant
   [Practical Prose guidelines](https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md)
   to each document’s audience and purpose.
   Use [Review Structure](review-structure.md) for hierarchy and the ladder of
   inference. Use [Edit and Evaluate](edit-and-evaluate.md) for the language and form
   pass. Check headings, terminology, captions, meaningful link labels, citation
   placement, navigation, typography and figure legibility against the intended editions
   and the host design system.
   Check navigation from first arrival and on return.
   From the opening, locate both the foundations and the precise result.
   Then return by contents, bookmark, or saved link and recover a sought passage in
   context. Check that headings and link labels distinguish destinations.
   Flag a wrong placement or misleading visual independently of the underlying claim’s
   correctness. Verify rendered findings in the selected web, Markdown, and PDF outputs
   when built.

4. **Citations and cross-references.** Assign a dedicated reviewer when delegation is
   authorized. Give them the revised snapshot, source inventory, claim and term records,
   and any crosswalk. Audit citation completeness and accuracy, and check internal and
   external links. Identify material claims or quotations without support, check that
   references resolve to the intended version and precise passage, and read each cited
   passage needed for a material assertion.
   Record inaccessible sources or ambiguous locators.
   Check that descriptions and brief summaries match what the cited content says.
   Check headings, definitions, figures, results, and companion links for correctly
   named destinations and working returns where expected.
   For code, Lean, and other technical inputs, follow
   [Build a Crosswalk](build-a-crosswalk.md) to check the meaning and scope of each
   material mapping from informal idea to exact source or evidence and back as
   appropriate. Record where a connection is direct, inferred, partial, or missing.
   Check that citations and links survive in the built editions.
   When an FAQ is selected, verify its answer scope, source targets, and open statuses
   as part of the audit.
   Use the [citation and evidence records](evidence-and-run-records.md) and divide the
   work into independent checks so a later validator can reuse the inputs and recheck
   only what changed.

## Repair and Retest

1. Record each finding with an ID, pass, artifact revision and locator, question or
   failure, consequence, available evidence, and suggested repair.
   Link affected glossary records, claims, figures, or editions where relevant.
   Use `review-adversarial-<slug>.md` when writing a separate report.
   Use [Track Clarifications](track-clarifications.md) for consequential questions the
   available material cannot resolve.
2. For each reader question, choose the smallest repair that gives the reader what they
   need when they need it.
   Reorder prerequisites or part boundaries, introduce the missing concept or notation,
   add or correct a cited glossary entry and link its useful occurrence, or supply an
   example, bridge or intermediate step in the text.
   Put a lengthy optional derivation or tangent in a companion section or cite an
   authoritative source you have read.
   At the point of use, summarize what the cited material explains in one or two
   sentences, why it matters here, and link the relevant page, section, theorem, or
   example. Keep enough of any essential premise or reasoning in the explainer for the
   reader to evaluate the main claim.
3. On an edit request, apply the repairs in scope.
   Give each material finding a disposition with a reason.
   Ask the author a focused question or narrow the claim if the evidence cannot settle
   it. Recheck revised claims, terminology, links, diagrams, and dependent outputs.
   Have a reviewer retrace a changed reading path from the relevant prerequisite, or
   reread the full draft after broad reordering.
   For an application task, use a comparable unfamiliar case without hints.
   After a substantive technical correction, rerun the expert challenge or proof check
   and confirm the expert’s route still reaches the updated support.
   Compare what the newcomer learned with the expert’s verified version of the same
   claim. A repair fails if it hides a necessary assumption or technical distinction, or
   requires knowledge the reader has no route to acquire.
   Give each finding an observable retest for its reading path.
   Check an unchanged passage where a repair could cause collateral edits.
4. Repeat only where a material finding remains, a change introduced a new one, or a
   dependency changed. Reaudit affected source links after fixes and use the current
   artifact revision for disposition.
   Close a material finding only when the recheck demonstrates the fix, or record the
   remaining limitation or question and its effect.
   A full release stays in review if either reading path has an unresolved central
   defect. When the requested scope or available evidence prevents further work, deliver
   the located open findings and the checks still needed.

Deliver the revised draft when authorized and a review record with evidence,
dispositions and retest results.
Report the review method, what remains unresolved, and which edition was checked.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/edit-and-evaluate.md`

~~~markdown
# Edit and Evaluate

Use this recipe for a substantive, reader-centered review or editorial revision.
Start with the requested artifact, its reader brief, and the available evidence.
For a review-only request, return findings and preserve the source.
For a full edit, use the
[full-edit shortcut](https://github.com/jlevy/practical-prose/blob/main/shortcuts/shortcut-full-edit.md)
and deliver its companion review.

1. Apply the
   [Common Doc Guidelines](https://github.com/jlevy/practical-prose/blob/main/docs/common-doc-guidelines.md),
   [Practical Prose guidelines](https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md),
   and the
   [quick checklist](https://github.com/jlevy/practical-prose/blob/main/shortcuts/practical-prose-quick-checklist.md).
   For high-stakes work, separate the lint, claim, reasoning, and purpose passes.
2. Apply clear, meaning-preserving changes within the requested scope.
   Flag proposed changes to factual meaning, scope, evidence, or claim strength for a
   decision. Record any substantive change the user authorizes and recheck its evidence.
3. Test a task the document should help readers do.
   For an explainer, ask a reader to apply the argument to an unfamiliar case and find
   the supporting passage.
   Record the result, any help given, and whether it was observed or simulated.
4. When scoring is requested or part of a pilot, use the
   [rubric](https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-rubric.md).
   Keep baseline and retest comparable.
   Explain scores, apply NA and ERR according to their anchors, and preserve findings
   even when a score rises.

Deliver the requested revision or review with meaningful changes, remaining issues, and
the result of the reader check when run.
Verify the diff for changed meaning and format the Markdown with the project formatter.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/build-local-editions.md`

~~~markdown
# Build Local Editions

Use this recipe to turn existing manuscript and companion materials into reading
editions. Start with the selected Markdown, assets, approved data records, and a tested
KPress pin. Use
[Using KPress](https://github.com/jlevy/kpress/blob/main/.agents/skills/using-kpress/SKILL.md)
and KPress’s
[static publish runbook](https://github.com/jlevy/kpress/blob/main/docs/kpress-static-publish.runbook.md)
for the renderer’s shipped configuration and build procedures.

1. Use one Markdown source per prose view.
   Use the project’s design system or adopt a profile suited to its readers.
   For multiple independently revised papers, consider recording a sibling destination
   once as a document ID and anchor.
   Use the same small publication registry for series links and reading order when it
   removes duplication.
   Resolve targets for the assembled preview, hosted edition, and detached downloads and
   check their anchors in those outputs.
   The [Squares publication profile](publication-profile.md) is one option for technical
   papers. Use real links for separate reading views, indicate the current view, and put
   Markdown and PDF downloads in their own format row.
   Keep the prose centered as the contents rail changes.
   Preserve useful captions, glossary links, and footnotes across views.
   Give the selected FAQ its own URL and Markdown output in the Review’s shared shell.
   Show open statuses in plain text and include the same wording in any selected print
   edition. Omit the tab, output, and public records when the FAQ is disabled.
2. Render the approved views and data downloads to a fresh output directory.
   Publish only approved reader notes from the
   [clarification workflow](track-clarifications.md).
   Check the bundle and downloads for private working records.
   Use a readable print measure, static versions of important interactives, and
   clickable citation links.
   Keep the paper slug, edition, source revision, authorship, and tooling credits
   consistent. Build an offline HTML copy only when useful or requested.
3. Inspect mobile and wide web layouts, themes, keyboard and touch paths, and the
   no-script fallback. Open the PDF, check text and figure layout, and inspect external
   annotations. Verify anchors, downloads, and links at the intended base path.
   Record what passed and any unsupported feature.

Deliver the local bundle and manifest.
Use the existing KPress renderer and extension points before proposing a shared change.
For a shared KPress change, verify supported modes with KPress-owned fixtures.
Require zero added page bytes or requests for each optional feature on pages that do not
use it. Compare rendered output, manifests, and browser requests.
Keep project styling and upgrade checks with the consumer.
Before changing its pin, use the consumer’s fixtures to exercise the features it relies
on and record the old and new pins and the result.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/publish-to-github-pages.md`

~~~markdown
# Publish to GitHub Pages

Use this optional recipe to prepare a Pages preview or publish a verified edition.
Start with the checked bundle, destination repository and path, and the intended
visibility. Confirm permission before changing site settings, pushing publication files,
or deploying.

1. Inspect the current Pages publishing source and preserve existing routes.
   Stage the files cleared for publication in a fresh directory, including the reading
   views, downloads, and assets.
   Keep working materials and private data outside the staged artifact.
   For an unlisted public edition, omit it from indexes and sitemaps and set `noindex`
   on the HTML. Treat any public URL as public.
2. Serve the staging output under the final base path.
   Check internal routes, tabs, citations, and download targets.
   Provide this preview when the user has asked for staging only.
3. For an authorized deployment, reuse the existing workflow or use the
   [GitHub Pages custom workflow](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
   with a scoped deployment job.
   An artifact-based workflow publishes the entire host site.
   Assemble it with the new edition, verify representative existing routes, and publish
   those checked bytes.
   For branch-based publishing, limit changes to the approved paths.
   Preserve the last known good site for rollback.
4. Check the deployment result and verify the live article, PDF, and other selected
   downloads against the tested files.
   Record the deployed revision and return the live article and links to the formats
   built.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/revise-an-explainer.md`

~~~markdown
# Revise an Explainer

Use this recipe to apply a newer skill, additional editorial direction, a revised
source, or a combination of those changes.
Start with the last complete edition and its sources and manifest where available.

1. Preserve the baseline.
   Record the previous and current source revisions, skill or guidance revision, applied
   user directions, selected outputs, and renderer pin.
   Compare headings, locators, assumptions, statements, figures, and checking inputs.
   Identify added, changed, moved, and removed material.
   For an explainer that still teaches a superseded result, put a dated update beside
   the original result and link the current evidence.
   Retain the historical statement and its own scope.
   Check that readers can tell which result the paper explains and which is current.
2. Inventory every published claim, citation, term, mapping, visual, and check.
   Reconcile open questions and reopen resolved items when their evidence no longer
   holds. Recheck affected passages and reader notes.
   On a new source revision, mark prior results for reconciliation before carrying
   anything forward. Invalidate changed or uncertain dependencies and their dependents.
   A moved locator must resolve again even when its meaning is unchanged.
   When the prior records or mapping are incomplete, reread the affected source and
   recheck dependent views.
   If the affected set cannot be bounded, reread the full revised source and recheck
   every published claim and view.
   Treat new guidance and build changes as dependencies too.
   Follow dependencies until no further outputs or checks need updating.
3. Rerun the recipes that own the affected content.
   Repeat the affected adversarial passes when the reading path, claims or evidence, or
   presentation guidance changes.
   Reread the full explainer after broad changes to its teaching sequence.
   Revisit the visual shortlist when the teaching task or publication format changes.
   Check the revised source against each changed claim, define new terms, update or
   withdraw superseded findings, recheck affected FAQ answers and statuses, and
   regenerate affected crosswalks, examples, and rendered views.
   Record why any prior check can carry forward and what input comparison supports that
   decision.
4. Verify the replacement bundle before promotion.
   Run link and citation checks against the current revision.
   Check that all selected outputs name the same edition and current source revision,
   and that removed material leaves no stale anchors or unsupported claims.
   Preserve working downloads on a failed rebuild.
   Apply the host’s edition policy.
   If it leaves the version unchanged for site or metadata changes, record the new build
   separately.

Deliver the revised outputs and a summary of changes, checks rerun or reused, and
unresolved issues. Publish the replacement only when authorized.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/evidence-and-run-records.md`

~~~markdown
# Evidence and Run Records

Keep structured values in YAML and reader-facing reasoning in Markdown.
Use stable IDs for source, claim, and glossary records and give each material
correspondence a source locator.
Store observations about a cited passage or check at the revision where they were made.

| Record | Values to keep |
| --- | --- |
| Source | ID, canonical URL or local pointer, revision or access date, locators, access and reading status, and relevance when considered |
| Claim | ID, scope, assumptions, evidence and locators, evidence status, and any unsupported inference or remaining check |
| Glossary term | ID, label, defining sentence with Markdown emphasis, and cited source locators, with displayed alternates, search aliases, notation, or related terms as useful |
| Crosswalk | Stable link ID, claim and target IDs, pinned locators, relation and direction, abstraction levels, assumptions, basis, explicitness, coverage, and verification status |
| FAQ entry | Stable question ID, subject group, public question, status, supported answer or known portion, source and explainer locators, outstanding point if open, and checked revision |
| Citation or link check | Stable check ID, citing artifact revision and locator, claim ID or navigation purpose, expected target and locator, source ID and revision, verdict, evidence or reason, and review method |
| Review finding | ID, owning pass, affected records, revision and locator, question or failure, consequence, evidence, proposed repair, disposition, and retest result |
| Clarification | Stable ID, kind, state, snapshot, question, consequence, checked evidence, affected IDs, blocking IDs, and the relevant request, resolution, or revisit condition |
| Run and edition | Selected recipes, inputs and versions, artifact paths, dependency links, checks with status, edition and build identities, and publication details when applicable |

## Cite the Exact Support

Put a named citation or footnote beside the statement it supports.
Follow the project’s citation style consistently.
A short reference to the whole work can support a claim about the work as a whole.
For precise claims, link the page, section, theorem, table, figure or data field needed
to check them.
For code, use a commit permalink to the relevant path and line range, such
as `blob/<full-commit>/<path>#L20-L31`. Cite the range that supplies the warrant.
For Lean add the fully qualified declaration name, module, and checked revision.
Tie a test or runtime claim to the exact case and recorded conditions.
Give further-reading citations a brief explanation of what the passage answers and why
it matters here. Use Softschema source IDs and locators to supply the same links to
Markdown, HTML, PDF and generated views.

## Make Citation Checks Independent

Keep one reviewable check per claim-to-evidence link or navigation target.
Supply the checked statement in context, scope or assumptions, expected relationship,
target excerpt or locator, and both revisions.
Keep internal links checkable relative to the published root.
Let checkers report `supported`, `partial`, `unsupported`, or `unverified` for evidence,
and record whether navigation reaches the intended target.
An HTTP success code or an existing heading establishes reachability only.
Keep the reason and the evidence consulted with the verdict.

Use resolver and structural checks for IDs, paths, anchors, and versioning.
Where delegation is authorized, batch independent citation comparisons by source and
revision and let a fast available model compare each claim with the relevant excerpt in
parallel. Ask it for a located verdict and reason per check.
A strong reviewer examines central inferences, partial or unsupported evidence,
ambiguous targets, disagreements, and unavailable sources.
Sample accepted routine checks.
Keep unreviewed items visible and invalidate affected checks if the claim, source,
locator, or relative route changes.

Keep evidence status and inference separate.
Evidence status describes how a claim was established, such as reported, derived,
reproduced under stated inputs, or formally checked within a stated scope.
The
[Practical Prose guidelines](https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#r1-discipline)
order the writer’s reasoning from observation through judgment and interpretation to
implication. Support each material move or state its assumption.

Use the
[Softschema specification](https://github.com/jlevy/softschema/blob/main/docs/softschema-spec.md)
to bind the handoff fields.
Validate stable payloads with `softschema validate --require structural`. Check ID
uniqueness and cross-record references separately.
Record which checks ran and their results.
Inspect whether a citation or reproduction actually supports the claim at its stated
strength.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

### `references/publication-profile.md`

~~~markdown
# Squares Publication Profile

Use this profile for a shared, paper-like appearance across the selected views.
Start with the
[Squares design system](https://github.com/jlevy/squares/blob/main/packing/devtools/templates/paper-design.md)
and the host’s tested KPress configuration.

Use the
[Ojoshe structural-device guide](https://github.com/jlevy/ojoshe/blob/main/docs/project/structural-devices.md)
and [gallery](https://ojoshe.com/devices/) for examples of definition blocks, callouts,
and icons. Use an icon to reinforce a visible label and keep the definition or callout
body available in print and without scripts.

- Use serif prose, sans display and controls, italic serif major headings, and one
  theme-aware accent. Keep the text column centered with or without the contents rail.
  Use wider rails when space permits and a drawer on narrow layouts.
- Use ordinary links styled as tabs for separate pages.
  Identify the active view and keep PDF and Markdown format actions separate.
  Place the theme and reading controls in their existing host location, using the
  Squares contrast icon for a new Squares-style shell.
  Check long labels and wrap in the actual layout.
- Give infographic frames and rectangular labels square corners.
  Include captions, a text alternative, and a static equivalent for important
  interactions.
- Put claim-level references in notes with live source URLs.
  Check direct note returns, keyboard and touch previews when enabled, and a working
  anchor fallback. In print, show and verify clickable external links.
  For Letter, start with 1.25-inch side margins and 16.2-point major headings, then
  check the actual pages.
- Link the original resource and any repository, credit actual contributors and
  oversight, and use a plain publication date.
  Add linked credits for Practical Prose and KPress where they were used.

Use the host’s current publication conventions when adapting the profile.
Confirm the same roles and clear navigation across the web, print, and companion views.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
~~~

## References

- [Homotopical Encryption Paper 1 reading edition][paper1], with its linked companion
  views, [publication design][paper1-design], and the
  [glossary preview plan][paper1-previews].
- [Squares Part I][squares-paper], [paper design system][squares-design],
  [site navigation styles][squares-tabs], and [three-paper plan][squares-series]. The
  [series review](review-2026-12-01-ultimate-explainer-skill.md#squares-explainer-comparison)
  records practices carried into the skill and their source locations.
- [Ojoshe structural-device guide][ojoshe-devices], [device gallery][ojoshe-gallery],
  and [KPress upgrade PR][ojoshe-upgrade-pr].
- [KPress][kpress], [footnote popover plan][kpress-footnotes],
  [Softschema guide][softschema-guide], and [Softschema specification][softschema-spec].
- [Paper 1 Pages workflow][paper1-pages] and
  [GitHub Pages workflow documentation][pages-workflow].
- [Practical Prose principles][pp-principles], [guidelines][pp-guidelines],
  [rubric][pp-rubric], and [full-edit shortcut][pp-full-edit].
- tbd `new-plan-spec`, `new-research-brief`, and `suggest-upstream-improvements`
  shortcuts, the `plan-spec` template, the `cli-agent-skill-patterns` guideline, and the
  `agent-skill-distribution` and `agent-skill-bundle-publication` documents.

[agent-skills]: https://agentskills.io/specification
[skills-cli]: https://github.com/vercel-labs/skills
[pp-skill-install]: https://github.com/jlevy/practical-prose#agent-skills
[pp-common]: https://github.com/jlevy/practical-prose/blob/main/docs/common-doc-guidelines.md
[kpress-skill]: https://github.com/jlevy/kpress/blob/main/.agents/skills/using-kpress/SKILL.md
[kpress-publish-runbook]: https://github.com/jlevy/kpress/blob/main/docs/kpress-static-publish.runbook.md
[kpress-host-integration]: https://github.com/jlevy/kpress/blob/main/docs/kpress-operations-and-host-integration.md
[kpress-structural-plan]: https://github.com/jlevy/kpress/pull/93
[pp-suitability]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#p1-suitability
[pp-depth]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#p4-depth
[pp-soundness]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#r2-soundness
[pp-precision]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#r3-precision
[pp-verifiability]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#g1-verifiability
[pp-organization]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#f1-organization
[pp-discipline]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md#r1-discipline
[paper1]: https://jlevy.github.io/thinking/explorations/homotopical-encryption-paper1-explainer.html
[paper1-design]: ../../../../explorations/homotopical-encryption/design-system.md
[paper1-previews]: ../../../../explorations/homotopical-encryption/glossary-annotations.plan.md
[squares-paper]: https://squaremath.org/papers/n11-lower-bounds-explainer.html
[squares-design]: https://github.com/jlevy/squares/blob/main/packing/devtools/templates/paper-design.md
[squares-tabs]: https://github.com/jlevy/squares/blob/main/packing/devtools/templates/site-nav.css
[squares-series]: https://github.com/jlevy/squares/blob/main/docs/project/specs/done/plan-2026-10-05-n11-explainer-series.md
[ojoshe-devices]: https://github.com/jlevy/ojoshe/blob/main/docs/project/structural-devices.md
[ojoshe-gallery]: https://ojoshe.com/devices/
[ojoshe-upgrade-pr]: https://github.com/jlevy/ojoshe/pull/13
[thinking-plan-pr]: https://github.com/jlevy/thinking/pull/9
[kpress]: https://github.com/jlevy/kpress
[kpress-mobile-pr]: https://github.com/jlevy/kpress/pull/89
[kpress-examples]: https://github.com/jlevy/kpress/blob/main/examples/README.md
[kpress-contract]: https://github.com/jlevy/kpress/blob/main/docs/kpress-design.md
[kpress-footnotes]: https://github.com/jlevy/kpress/blob/main/docs/interactive-footnote-popovers.plan.md
[kpress-print]: https://github.com/jlevy/kpress/blob/main/docs/project/research/research-2026-09-05-print-ready-pdf-output.md
[metab-kpress]: https://github.com/jlevy/metabrowser/blob/main/docs/plugins.md
[paper1-pages]: https://github.com/jlevy/thinking/blob/1b426ac63acdad69895ed2ed9b14387b9861c96e/.github/workflows/pages.yml
[pages-workflow]: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
[softschema-guide]: https://github.com/jlevy/softschema/blob/main/docs/softschema-guide.md
[softschema-spec]: https://github.com/jlevy/softschema/blob/main/docs/softschema-spec.md
[pp-license]: https://github.com/jlevy/practical-prose/blob/ec876e5deafea7c2171c58dc89400a12dca58c3a/LICENSE
[pp-guides]: https://github.com/jlevy/practical-prose/blob/main/docs/writing-practical-guides.md
[pp-checklist]: https://github.com/jlevy/practical-prose/blob/main/shortcuts/practical-prose-quick-checklist.md
[pp-principles]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-principles.md
[pp-guidelines]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md
[pp-rubric]: https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-rubric.md
[pp-full-edit]: https://github.com/jlevy/practical-prose/blob/main/shortcuts/shortcut-full-edit.md
[pp-reader-pr]: https://github.com/jlevy/practical-prose/pull/41

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
