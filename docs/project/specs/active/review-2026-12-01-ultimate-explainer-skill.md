# Editorial Review of the Ultimate Explainer Plan

## Scope and Findings

This review covers the plan, the copy intended to ship, and upstream ownership.
It serves the skill implementer and editors assessing the two pilots.
The comparison uses Practical Prose revision `9ce79e5`. End-to-end pilot runs of the
skill remain pending.

| Finding | Editorial decision |
| --- | --- |
| **R1, G1 and G2.** The plan already separates evidence status from inference. A theorem check and a claim about the theorem’s application have different warrants. | Keep both axes. Require the technical reviewer to record the evidence and first verdict before reconciliation. |
| **P1 and P4.** The original reader gate named tasks but gave no way to distinguish recognizing an answer from applying it. | Add an unfamiliar example, record help given, and distinguish a simulated reader from an observed human attempt. |
| **E1–E3 and F1–F3.** Terminology, captions, links, and staged disclosure already have editorial owners. | Cross-reference the dimension rules and guide playbook. Keep format and navigation implementation in KPress. |
| **E1, F3 and G1.** A glossary sentence travels outside its entry heading. A syntax check can validate emphasis and alternates, while a reviewer can judge meaning. | Read the sentence without the heading. Verify source, scope, and circularity, record deliberate exceptions, and check that print, full entry, and preview preserve its emphasis. [Holloway’s definition style](https://www.holloway.com/g/editorial-style#boldface-usage) |
| **J1 and G2.** A higher score could follow from dropping a hard claim, or from comparing unlike artifacts. | Keep the brief, claim sample, and assessment scope visible. Preserve failed checks alongside scores. |

Two decisions remain for the pilot owner.
Test whether the reader-task example improves on the existing Purpose audit and whether
withholding the writer’s verdict helps expose a misattributed check.
The plan names a before/after criterion for each.
Any upstream proposal depends on observations in two genres.

## Codebase, Lean, and Clarification Review

Astra 6.2 reviewed the repository and Lean profiles, the clarification workflow, and
their acceptance cases.
The review kept the paper workflow intact and gave each repository route an evidence
path from a reader-visible result to the source and the checks that bear on it.
In Lean, an imports graph can guide navigation.
An edge that claims proof dependence needs declaration-level evidence.
The build outcome, axiom report, and judgment about correspondence each answer a
different question.
[Lean proof validation](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)

Separate the kind of help from the item’s state.
A focused question can block one claim while the agent continues other work.
Record the sent question to support resumption.
Keep requests and replies in the working register.
Give a reader only the approved limit beside the affected passage, then remove or revise
it once its evidence changes.
The skill owns this workflow and uses ordinary Markdown for the block.
Consider a shared renderer feature after two consumers demonstrate a common need.

## Structural Review and Visual Selection

The structural pass applies Practical Prose F1 to the outline and R1 to each central
inference. A source report, a reproduced result, and an application forecast need
separate support. The outline groups related tasks and gives the reader a way to find
context, derivation, checks, and implications.
This review fits between the draft and copy editing.
Technical review still checks the underlying claims.
[Practical Prose guidelines](https://github.com/jlevy/practical-prose/blob/main/docs/practical-prose-guidelines.md)

The visual recipe asks how the user wants to participate, then chooses a count and
compares formats per teaching task.
Verify that delegated selection proceeds, guided selection reflects the stated
preferences, and requested sign-off holds only the relevant production.
A static figure is often sufficient.
Extra interaction or motion needs a reader task and a usable fallback.
Public examples show approaches.
The publication profile comes from the project’s needs.

## Adversarial Review and Skill Distribution

The paired reads assign distinct questions to the same draft.
The final citation and cross-reference reviewer checks the revised snapshot after the
pair’s repairs. Presentation may run in parallel with that audit or afterward, with
rechecks for changed placements or targets.
The explanatory pass tests whether the intended newcomer can follow the complete reading
path. The technical pass checks truth and scope, including whether an expert could
scrutinize the exact argument.
An independent specialist can provide a domain review where available.
A model’s expert-perspective read has its own stated limits.
The presentation pass applies the applicable Practical Prose guidance and checks whether
readers can use the selected editions.
This separates P1 and P4 from R2, G1 and G2, and keeps presentation findings
attributable to the relevant E and F rules.

The two readers must arrive at the same claim with its assumptions intact.
Repair a prerequisite in the newcomer’s path and verify it against the exact statement
in the expert’s path.
Test both routes from the opening and a lookup from the outline or a saved link.
Common Doc already covers reader respect and orientation.
Practical Prose P1, P4, F1, R2, and R3 cover the underlying standards.
The skill owns the paired review method.
A further upstream example needs evidence that the current guidance misses a recurring
problem across genres.

The plan uses this editorial control case for the next implementation test.

| Seeded passage or property | Expected finding and retest |
| --- | --- |
| A first example assigns weights 1 and 3 to values 2 and 6 before explaining a weight. | The reader asks what the two weights do at first use. Define the term before the example, link the glossary when useful, and show how each weight affects its contribution. In a fresh case with values 1 and 5 and weights 3 and 1, a reader can justify 2. |
| The worked answer is 10. | The correctness reviewer computes `(1 × 2 + 3 × 6) / (1 + 3) = 5`. Recheck the number and the denominator in prose, figures and any cited derivation. |
| The repaired example is correct, but the general rule claims it works for any weights. | The expert-perspective reviewer retains the example and requires a nonzero sum of weights. For an ordinary weighted mean, also state the nonnegative-weight convention. Give the formal statement and boundary case a direct link from the main path. |
| The worked example is nested under speculative applications. | The presentation reviewer moves it under the explanation of the method, before use elsewhere, and checks the resulting heading hierarchy and navigation. |

For the technical mapping control, an import can identify the file containing a
declaration. It establishes no proof-dependency edge by itself.
A cited theorem under a finite-input assumption cannot support an unconditional claim.
Retain a correctly labeled scope-limited mapping.
Check that locators and return links still resolve after editorial moves and in the
selected editions. This exercises Practical Prose G1, G2, and F1.

A source link can answer an optional extension if the explanation states the source’s
result and relevance at the point of use.
The weighted mean formula itself stays in the explainer because the reader needs it to
check the example. This applies the Common Doc first-principles and layering rules along
with Practical Prose G1 and G3. The control is an editorial walkthrough, and the forward
test still needs to be run.

Keep check records granular enough for parallel verification.
The validator receives the claim, its scope and precise target at the checked revision.
A resolved URL is a positive navigation control, while weakly related text at that URL
is a negative evidence control.
Check target and claim together, record the verdict per relationship, and reserve expert
attention for material or ambiguous cases.

Paper 1’s local visual pilot illustrates how aligned inputs make a changed condition
visible and how a static comparison can preserve an interactive figure’s conclusion.
The visual acceptance case asks the same question of each edition and checks layout and
links separately.

The standalone layout keeps the entry point small and provides one portable folder for
clean installs.
There is a manual tagged-install route even when an adapter or dependency
is unavailable. The plan separates KPress renderer procedures from Ultimate
Explainer-specific publication choices, and requires smoke checks in two KPress contexts
before removing equivalent in-skill guidance.
Both plans use maintainer checks without imposing them on the person installing the
skill.

## Review of the Copy Intended to Ship

Read the entry point and all eighteen reference blocks as an implementer receiving only
the copied files. The specimen routes a glossary-only request directly to source
definitions, accepts existing prose for rendering, and reserves live release for an
authorized destination.
The KPress matrix places renderer contract tests in KPress and upgrade checks in each
downstream client. KPress’s suite uses its own examples and fixtures.
These satisfy P1.5 and P2.1 for the proposed routing and ownership.
They still need the forward tests specified in the plan.

The following findings were sent to the plan editor before packaging.

| Location and rule | Failure to exercise | Requested correction |
| --- | --- | --- |
| Pages recipe, staging and deployment (P2.2, R2.3) | A fresh artifact containing just the new edition can displace an existing sibling page on a whole-site deployment. A partial bundle can lack a PDF. | Stage and check the complete deployment artifact for an artifact-based site, including an existing route. Limit branch publication to approved paths. Return links for available formats. |
| Revision recipe, dependency inventory (G1.4, R2.3) | With an incomplete map, the editor may be unable to bound the affected source. A surviving chart can still rely on a withdrawn claim several steps away. | Follow dependents to closure. When the affected set cannot be bounded, recheck the full source and all dependent views. Apply the host’s stated edition policy. |
| Edit and Evaluate, deliverables (P1.5) | A review-only request and a full edit imply different permission to change the manuscript and different deliverables. | Keep review-only work read-only. Link the full-edit shortcut and include its companion review for a full edit. |
| Implementation Phase 1 and Recipe Catalog (F1.2, F2.2) | “Write the skill entry point” invites new prose. Labeling Pages “7” confuses optional publication with the seventh workflow stage, review. | Direct implementers to copy and compare the reviewed blocks. Label Pages optional in both catalogs. |

The source preparation, research, writing, glossary, crosswalk, visual, technical
review, local build, evidence record, and profile references each give the operator a
usable input and an observable output or check.
Common Doc review covered headings, link labels, list structure, and the guideline
footer in the proposed files.

## Accepted Corrections and Validation

The editor applied all four changes.
The Pages recipe preserves sibling routes, the revision recipe requires a full recheck
when affected work cannot be bounded, the editorial recipe distinguishes review from
full editing, and the implementation plan requires verbatim packaging.
The plan leads with deliverables and recipe selection before the implementation steps
and copy.

The proposed package passed frontmatter, formatting, route-table, and internal-link
checks after verbatim extraction.
Practical Prose metrics served as a language check.
For the adversarial revision, the exact 19-file package passed the skill validator and
relative-link checks from isolated Codex and Claude Code directory layouts.
Removing the adversarial recipe failed the completeness check.
The weighted-mean correction and comparable new case were verified by calculation.
The implementation pilots will exercise live host discovery, edition rendering, source
refresh, and the three review passes.

## Practical Prose Proposal Review

Astra compared both proposals against Practical Prose revision `fc0b2a7`. These are
editorial control cases reviewed by a model.
They establish what support the text contains.
Human reader outcomes remain untested.

| Genre | Baseline and probe | Revision and expected retest |
| --- | --- | --- |
| Explainer | The draft calls the median robust and gives `1, 2, 100` with a median of 2. The headline is clear. Ask for the median of `1, 2, 3, 100` and the rule supporting it. The text has no rule for answering 2.5. | State that a sample with an even number of ordered values uses the mean of the middle two. A fresh probe with `1, 4, 8, 90` has an answer of 6 and a supporting rule. |
| Decision memo | The draft recommends renewal under a €10,000 cap and cites a €9,800 quote. Ask how to handle a €9,700 fee plus €500 in mandatory setup. The underlying policy counts both fees, but the memo never states that rule. | Add the rule. A fresh €9,600 quote plus €450 requires escalation, and €9,000 plus €450 remains within the cap. Both decisions now trace to the memo. |

The new-case check adds a way to observe application under Suitability (P1.2, P1.5–6)
and Depth (P4.5). Keep it optional for tasks where readers must apply a rule or
boundary. Preserve the canonical score anchors and document the limits of the
observations under Factuality (G2.2). No guideline exception is needed.

For the verdict-withholding proposal, the existing claim audit caught two attribution
errors: an explainer called a reported table value an independent reproduction, and a
decision memo called a vendor’s measurement the buyer’s own.
It retained the controls that correctly attributed the table and described the buyer’s
cost recalculation. The variant that withheld the initial verdict produced the same
decisions. Keep the handoff in the skill while its benefit remains unproven (R4.2,
G1.3–4, G2.1–4).

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
