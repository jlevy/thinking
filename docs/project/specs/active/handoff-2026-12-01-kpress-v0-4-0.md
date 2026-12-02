---
title: KPress v0.4.0 Implementation Handoff
description: Starting point, PR sequence, skill changes, and release criteria for reusable structural blocks and definitions in KPress.
date: 2026-12-01
---
# KPress v0.4.0 Implementation Handoff

Implement reusable structural blocks and glossary support in [jlevy/kpress][kpress],
starting above [v0.3.13][baseline]. Use the open [KPress design PR #93][design] as the
architectural starting point.
Keep implementation, tests, skill maintenance, and release work in the KPress
repository. This document and the [Ultimate Explainer plan and review][thinking-plan]
supply the public adopter requirements.

## Start in KPress

1. Fetch main and tags in a clean KPress worktree.
   At this handoff, v0.3.13 and main both point to `174bfb1`. Check the current remote
   before choosing a base and retain later stability fixes.
   The published v0.3.13 wheel and source archive are available from
   [PyPI][baseline-pypi].
2. Read KPress’s [project instructions][agents], [supply-chain policy][supply-chain],
   and [development guide][dev]. Load tbd state and policy grants on the branch used for
   the work. Read the [delivery plan][delivery],
   [structural block architecture][structure], and
   [definitions architecture][definitions] at the pinned design head `9a80644`. The
   design PR is documentation-only.
   Its six CI jobs passed at that head, and a local merge check against v0.3.13 was
   clean. Verify the design against current source and rerun CI on any updated PR head.
   [Design CI][design-ci]
3. Track implementation in KPress.
   The design task `kpr-j1rl` is closed and synced.
   `kpr-4q0a` covers broader interactive footnote work, and `kpr-xsog` tracks inline
   site export. The Thinking implementation bead `th-7iyd` and Paper 1 follow-up
   `th-48o3` stay with their owners.
   Branch from current KPress main for independent changes.
   If concurrent work needs dependent PRs, follow KPress’s tbd stack guidance and
   applicable authorization.
   Merge and release follow the permissions in the implementing session.

## Implementation PRs

| Change | Deliverable and gate |
| --- | --- |
| **Refresh the design** | Resolve #93 against current main. Mark shipping v0.3.13 behavior, public API choices still open, and the proposed v0.4.0 cut. Update the asset matrix to distinguish supported site modes from single-document output and offline completeness. |
| **Static structural blocks** | Feed a narrow normalized labeled block into the existing render path. Accept a plain label, parsed body or equivalent safe body boundary, optional stable anchor, and neutral or supplementary semantics. Start with visible text labels and scoped CSS. Test two real adapter specimens before freezing the seam. Preserve existing Markdown, trust modes, and nested content such as code, math, links, and footnotes. An ordinary block needs no JavaScript. An approved reader note can use the same static block. |
| **Definition records and checker** | Compare two real normalized inputs before committing to a public `kpress.definitions` contract. Start with an authored ID, term, short inline Markdown definition, and optional declared alternates and source references. Implement deterministic validation and the proposed `kpress definitions check FILE` once the input shape is justified. Keep the Python check usable from an installed wheel without Node, browser tooling, Softschema, or network access. |
| **Native glossary entries** | Build on the static paths as needed. Keep the authored entry ID independent of the visible heading slug, report collisions, and preserve published URLs. Use the same short definition and emphasis in the full entry, raw Markdown, print, and any later preview. Keep an ordinary term link to the full entry and allow a link back to its teaching passage. Verify local and cross-page destinations, fragments, and project base paths. |
| **Optional linked previews** | Start only after a second host exercises the same interaction with native fallback. Paper 1 is one pilot. An Ojoshe label or a Squares term list alone establishes a different use. Build a page-scoped native ESM enhancement using the existing behavior and overlay seams where practical. Try a separate accessible control and an enhanced link on real browsers before choosing. |
| **`using-kpress` and examples** | Improve guidance for shipped behavior independently of the feature stack. Add new feature guidance alongside the merge that ships it. Keep source and mirror aligned, and test a copied tagged skill outside the checkout. See [Skill and Tooling](#skill-and-tooling). |

Blocks and the checker are independent.
Entries follow once their inputs are ready.
Aim for blocks, a checked definition interface, and native entries as the useful v0.4.0
cut. Let the preview wait for reuse and browser evidence without holding the static
release. A shared icon catalog, expanded authoring grammar, and complete single-file
offline publishing each need their own case for inclusion.

## Implementation Details That Affect the Contract

- **Render boundary.** Start with `format/render.py`, `format/markdown.py`,
  `format/model.py` and the existing tree-transform or publisher extension seams.
  The current tree transform is post-parse, so confirm it can preserve body boundaries,
  sanitization, anchors, reading order, and asset-use facts.
  Keep Markdown parser tokens internal.
  Continue to use the existing page template, trust policy, and `kpress.contract`.
  Change public symbols, docs, tests, and relevant goldens together.
  [KPress design][kpress-design]
- **Definition grammar.** The short defining sentence must stand alone with the full
  term in bold. Bold each whole alternate group, including parentheses and `or` for
  aliases. An abbreviation uses parentheses without `or`. Examples are **vertex (or
  node)** and **directed acyclic graph (DAG)**. Parse with the inline Markdown machinery
  rather than matching raw text.
  Test missing or extra bold, malformed alternate groups, duplicate keys and IDs,
  invalid links, and deterministic diagnostics.
  Grammar, scope, circularity, and source authority require editorial review.
  [Definitions design][definitions] · [Thinking review][thinking-review]
- **Stable destinations.** Put the authored ID on the entry or its wrapper.
  Keep existing heading slugging independent.
  Detect collisions with document and host IDs, including two mounted fragments.
  A heading rename should preserve its links.
  Use ordinary links in print and without scripts.
  Treat relative URL resolution as a host or publisher concern after routes are known.
  [Native entries and routes][definitions-routes]
- **Interactive behavior.** Treat linked content as an accessible nonmodal panel.
  Make the full entry reachable when scripts fail or targets are absent.
  Test deliberate keyboard opening, forward Tab into its link, reverse focus transfer,
  Escape and focus restoration, outside dismissal, touch, modified link activation, and
  Back/Forward. Exercise two fragment roots, teardown and rebind, adjacent footnotes, and
  generic same-page tooltips.
  Keep the canonical static content in print.
  Preview data should be page-local, sanitized, and activated only by a matched eligible
  term link. [Preview interaction][definitions-preview]
- **Unused feature cost.** No added HTML, inline payload, CSS, scripts, icon bytes,
  preloads, transferred bytes, or requests for unused documents.
  Select feature assets from trusted render facts.
  Keep the default stylesheet and script closures byte-identical on unrelated documents.
  In `format/assets.py` and `publish/build.py`, reuse the typed manifest and per-page
  selection. Resolve `asset_policy="all"` explicitly because it currently promises the
  complete reader closure.
  Preserve its existing base behavior and settle page-scoped optional additions in the
  public contract before shipping.
  The site builder supports `linked` and `hashed` output, and hosts can serve assets
  using `hosted`. The publisher currently rejects `inline`. A single-document inline
  style path does not establish interactive offline support.
  [Asset design][structure-assets] · [Shipping asset modes][publish-modes]

## Skill and Tooling

Use [`using-kpress`][skill] as the short entry point for three routes.
Render or export a document, build a static site, or embed rendered fragments.
Put commands, examples, and troubleshooting in the [existing runbook][publish-modes],
[host integration reference][operations], and [runnable examples][examples]. Have the
skill surface the decision, relevant prerequisites, and validation checks.
Document shared blocks, checker, native entries, and preview behavior as each ships,
with clear version availability and a fallback where useful.

The repository’s `.agents` and `.claude` skill copies were identical at v0.3.13. Choose
one source and add a drift check if the revised skill needs a mirror.
Keep links usable for a copy installed outside the KPress checkout.
Prefer authoritative documentation at the selected release or source revision, plus the
installed CLI’s help for actual flags.
If a procedure must be available offline, package only the needed excerpt from the
authoritative document and check it for drift.
The Python distributions currently exclude both repository-specific skill trees.
Test the skill as a separate complete bundle before planning an installer or another
distribution path.

Inventory the existing tbd, Flowmark, Practical Prose, and repren integrations before
changing them. [KPress #95][tbd-upgrade] already brought the tbd integration to 0.12.1.
The tagged Makefile pins Flowmark Rust 0.3.2. Possible maintenance work includes stale
Practical Prose invocation guidance or generated references that no longer match their
owner tool. Verify the current command or setup first.
Use the owning installer for generated files and keep unrelated tooling upgrades in
separate PRs. KPress’s own packages qualify for the first-party cool-off exemption under
repository policy. Pin first-party versions or commits, and apply the repository’s
third-party cool-off and lockfile rules to third-party changes.
[Supply-chain policy][supply-chain]

## Verification and Release

- **KPress fixtures.** Keep upstream CI self-contained.
  Use ordinary documents before and after the feature, feature enabled but unused in a
  mixed site, an existing tooltip document, and positive feature pages.
  Compare serialized HTML, per-page manifests, import maps, preloads, referenced CSS and
  JS bytes and cold-cache transfers.
  A mixed site may materialize an asset for a consuming page.
  Unused pages must never reference or request it.
  Prefer focused behavior and structure checks to unrelated changes in tree-hash
  goldens.
- **Public surfaces.** Exercise standalone pages, wrapped or embedded fragments, linked
  and hashed site output, narrower layouts, both themes, script-free output, native
  anchors and PDF. Check print definition emphasis, actual internal and external PDF
  destinations, and figure and caption layout where relevant.
  Keep the KPress fixtures about generic renderer behavior.
  Run `make verify` and `make test-browser` with the locked browser setup.
  Run the public examples and relevant CLI checks from an installed wheel outside the
  checkout. [Validation runbook][validation] · [Browser acceptance][browser-tests]
- **Adopters.** Ojoshe’s gallery is a specimen for mapped callouts.
  Preserve its glyph mapping and native anchors.
  Paper 1 is the glossary and linked-preview pilot.
  Compare the explainer and four companion views, local and shared validation, and PDF
  or script-free behavior before removing local tooling.
  Squares can exercise long-form layout, print, and assets if it adopts.
  Each client owns its tests and dependency pin.
  Adoption remains reversible by restoring the prior pin and adapter.
  [Ojoshe gallery][ojoshe] · [Paper 1 pilot][paper1] · [Squares paper][squares]
- **Release.** Publish v0.4.0 only when the included feature gates pass and release is
  authorized. Document included features, deliberate deferrals, public behavior, and how
  to adopt or disable it.
  Use KPress’s existing GitHub release and PyPI trusted-publishing workflow, then verify
  the tagged package in a clean environment.
  Report merged scope, CI, profile checks, adopter evidence, and unresolved decisions.
  [Release checklist][release]

## Ownership at the Publication Boundary

KPress owns generic markup, sanitization, design tokens, asset selection, accessibility
behavior, export guarantees, and reproducible examples.
Keep editorial correctness, Softschema datasets and validation policy, terminology and
glyph dialects, preview term selection, companion-page navigation, deployment, and
reader-facing clarification approval with their clients.
Paper 1’s quiet color, citation typography, and direct author links are publication
choices. A broken destination or PDF annotation belongs upstream only when a generic
KPress fixture demonstrates a renderer problem.
Route reproducible Markdown rewrite defects to the formatter owner.
[Paper 1 citation and definition practices][paper1-links] ·
[Ultimate Explainer upstream boundary][thinking-upstream]

[kpress]: https://github.com/jlevy/kpress
[baseline]: https://github.com/jlevy/kpress/releases/tag/v0.3.13
[baseline-pypi]: https://pypi.org/project/kpress/0.3.13/
[design]: https://github.com/jlevy/kpress/pull/93
[design-ci]: https://github.com/jlevy/kpress/actions/runs/46771897424
[delivery]: https://github.com/jlevy/kpress/blob/9a80644fb8b722366391f97af2afe0616082aac1/docs/project/specs/active/plan-2026-12-01-structural-blocks-and-definitions.md
[structure]: https://github.com/jlevy/kpress/blob/9a80644fb8b722366391f97af2afe0616082aac1/docs/project/architecture/arch-2026-12-01-structural-blocks.md
[structure-assets]: https://github.com/jlevy/kpress/blob/9a80644fb8b722366391f97af2afe0616082aac1/docs/project/architecture/arch-2026-12-01-structural-blocks.md#assets-for-consuming-documents
[definitions]: https://github.com/jlevy/kpress/blob/9a80644fb8b722366391f97af2afe0616082aac1/docs/project/architecture/arch-2026-12-01-definitions.md
[definitions-routes]: https://github.com/jlevy/kpress/blob/9a80644fb8b722366391f97af2afe0616082aac1/docs/project/architecture/arch-2026-12-01-definitions.md#native-entries-and-routes
[definitions-preview]: https://github.com/jlevy/kpress/blob/9a80644fb8b722366391f97af2afe0616082aac1/docs/project/architecture/arch-2026-12-01-definitions.md#optional-preview-interaction
[agents]: https://github.com/jlevy/kpress/blob/main/AGENTS.md
[supply-chain]: https://github.com/jlevy/kpress/blob/main/SUPPLY-CHAIN-SECURITY.md
[dev]: https://github.com/jlevy/kpress/blob/main/docs/development.md
[kpress-design]: https://github.com/jlevy/kpress/blob/v0.3.13/docs/kpress-design.md
[publish-modes]: https://github.com/jlevy/kpress/blob/v0.3.13/docs/kpress-static-publish.runbook.md#asset-modes
[operations]: https://github.com/jlevy/kpress/blob/v0.3.13/docs/kpress-operations-and-host-integration.md
[examples]: https://github.com/jlevy/kpress/tree/v0.3.13/examples
[validation]: https://github.com/jlevy/kpress/blob/v0.3.13/docs/kpress-validation.runbook.md
[browser-tests]: https://github.com/jlevy/kpress/blob/v0.3.13/docs/kpress-e2e-testing.runbook.md
[skill]: https://github.com/jlevy/kpress/blob/v0.3.13/.agents/skills/using-kpress/SKILL.md
[tbd-upgrade]: https://github.com/jlevy/kpress/pull/95
[release]: https://github.com/jlevy/kpress/blob/main/docs/publishing.md#release-checklist
[thinking-plan]: https://github.com/jlevy/thinking/pull/9
[thinking-review]: review-2026-12-01-ultimate-explainer-skill.md
[thinking-upstream]: plan-2026-12-01-ultimate-explainer-skill.md#guidance-to-upstream-into-kpress
[ojoshe]: https://ojoshe.com/devices/
[paper1]: https://github.com/jlevy/thinking/pull/10
[paper1-links]: https://github.com/jlevy/thinking/blob/c3fed5895e418f0148ac0fb329f2ce023243823a/explorations/homotopical-encryption/design-system.md#links-and-source-notes
[squares]: https://squaremath.org/papers/n11-lower-bounds-explainer.html

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
