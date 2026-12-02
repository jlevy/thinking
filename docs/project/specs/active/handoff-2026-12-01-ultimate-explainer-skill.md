---
title: Ultimate Explainer Skill Implementation Handoff
description: Repository bring-up, exact skill migration, durable design, end-to-end pilots, and first release.
date: 2026-12-01
---
# Ultimate Explainer Skill Implementation Handoff

Implement the portable `ultimate-explainer` skill end to end in
`jlevy/ultimate-explainer-skill` after the owner creates that repository.
Use [Thinking #9][thinking-pr] for the reviewed design and [the pinned plan][plan] for
the exact skill text.
The new repository owns the canonical skill, its durable design, and its validation.
Thinking supplies source material and reference editions.

## Starting State

| Item | Status and use |
| --- | --- |
| [Reviewed skill copy][copy] | Commit `72f1747` contains `SKILL.md` and 19 reference files, including the FAQ. The exact 20-file bundle passed formatting, frontmatter, relative-link, and completeness checks in two isolated copied layouts. Clean host discovery and forward recipe runs are still required. |
| [Thinking review][review] | Records the editorial decisions, Squares comparison, and already exercised checks. `th-7iyd` tracks the original skill work. `th-48o3` tracks the Paper 1 citation and definition practices. Keep status in Thinking accurate even when implementation tracking moves to the new repo. |
| [Paper 1 publication][paper1] | Merged reference edition with explainer, review, glossary, Lean crosswalk, and figures. Use its [design system][paper1-style] and outputs as an adopter example. Its host-specific build and dataset stay there. |
| [KPress v0.3.13][kpress] | Published baseline to test for the first edition build. [KPress #93][kpress-design] and the separate [KPress handoff][kpress-handoff] cover shared blocks and definitions aimed at v0.4.0. Use the released or explicitly tested source pin and native fallbacks while that work proceeds. |
| [Practical Prose][pp] and [Softschema][softschema] | Practical Prose supplies editorial rules and assessment. Softschema supplies validation tooling. The new skill owns the workflow, record shapes, and integration tests. |

Open the new repository and follow its local instructions.
The owner is supplying access to Thinking as a reference.
Build and review PRs in `ultimate-explainer-skill`. Coordinate shared renderer issues
through the separate KPress work.
Use the authorization in the implementing session for GitHub mutations, release, and any
public deployment.

## Bootstrap the Canonical Package

1. Initialize the owner-created repository with a concise README, a root LICENSE, a
   short `AGENTS.md`, and `docs/ultimate-explainer-skill-design.md`. Use tbd for
   implementation tracking and keep generated maintainer tooling outside the installable
   skill. Apply the [Common Documentation Guidelines][common-doc] and the relevant
   Practical Prose rules to all authored documents.
   Use [Practical Prose’s license setup][pp-license]. MIT covers project-owned code,
   scripts, schemas, fixtures, and tests.
   CC BY 4.0 covers project-owned prose, including the skill instructions and design.
   Use the same split for contributions.
   Preserve provenance and existing notices for reused material and make the terms
   discoverable from the installed bundle.
2. Put the complete bundle in `skills/ultimate-explainer/`. Copy the twenty reviewed
   Markdown blocks exactly from [Implementation-Ready Skill Copy][copy]. Use the local
   Phase 1 mirror only as an optional comparison.
   The pinned public plan is sufficient to reconstruct the whole bundle.
   Adopt tried changes to recipe prose only after updating and reviewing the plan during
   migration.
3. Put required templates and explainer-specific schemas under the skill’s assets
   directory. Add packaged scripts only for repeatable work that needs executable code,
   with fixture coverage.
   Keep maintainer validators, build acceptance, and synthetic inputs under `tests/`.
   Prefer a complete tagged source bundle for v0.1.0. An installer or package registry
   has no required role.
4. In the README, lead with what the skill delivers, the tested installation path, and a
   full example. Show a glossary-only run and a rerun using a revised source.
   Document optional tools by recipe, how to identify the installed revision, and how to
   upgrade without losing local changes.
   Link the design and the upstream project owners.

The following one-time extraction uses only Python’s standard library.
Save the pinned plan to `plan_path` and set `fresh_stage` to a new directory named
`ultimate-explainer` outside the target install.
Inspect and validate the complete staged bundle before moving it into the new
repository.

~~~sh
python3 - "$plan_path" "$fresh_stage" <<'PY'
from pathlib import Path
import re
import sys

source = Path(sys.argv[1]).read_bytes()
out = Path(sys.argv[2])
_, start, section = source.partition(b"\n## Implementation-Ready Skill Copy\n")
section, end, _ = section.partition(b"\n## References\n")
if not start or not end:
    raise SystemExit("Expected the pinned plan's skill-copy section")
blocks = re.findall(
    rb"^### `(SKILL\.md|references/[a-z0-9-]+\.md)`\n\n"
    rb"~~~markdown\n(.*?)^~~~\n",
    section + b"\n",
    re.MULTILINE | re.DOTALL,
)
files = dict(blocks)
if len(blocks) != 20 or len(files) != 20 or b"SKILL.md" not in files:
    raise SystemExit("Expected one SKILL.md and 19 distinct references")
out.mkdir(parents=True, exist_ok=False)
for name, body in files.items():
    path = out / name.decode("ascii")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(body)
PY
~~~

Keep `SKILL.md` short enough to route a run.
Load recipes on demand.
Ship the same canonical directory to both hosts.
For manual project installs, copy it to `.agents/skills/ultimate-explainer/` for Codex
or `.claude/skills/ultimate-explainer/` for Claude Code.
Test in a fresh session from outside the source checkout.
Installation of the skill and availability of commands are separate checks.
Use compatible local tools where available, with an exact reviewed fallback only where a
recipe needs it. [Agent Skills specification][agent-skills] ·
[Practical Prose distribution example][pp-skills]

## Write the Durable Design

Create `docs/ultimate-explainer-skill-design.md` in the new repository and link it from
the README. Give a maintainer the full architecture and the reason for each
consequential boundary.
Use the [full plan][plan] and [editorial review][review] to check coverage, then link to
the maintained recipe, schema, test, or runbook for details.
The suggested sections below cover the design without importing the dated implementation
narrative.

| Section | Content to carry forward |
| --- | --- |
| Purpose and boundaries | First-principles accessibility and expert rigor, research context, review, and usable editions. Describe paper, codebase, and Lean inputs and the scope of supported claims. |
| Recipe routing and data flow | Input intake and source retention, the default local sequence, selected recipes, companion views, FAQ opt-out and FAQ-only use, and the earlier recipes a revision can reopen. |
| Exposition and review | Scoped result first where useful, broader background, adaptive main and expert paths, approval before moving substantial background, strict inference ladder, paired reader and correctness checks, presentation, and final citation and cross-reference audit. Include how visual choices follow reader tasks and how print and script-free figures preserve the same inference. |
| Evidence and records | Source, claim, citation, glossary, FAQ, clarification, crosswalk, and run manifest contracts. Stable IDs and locators. Evidence status and inference rung. Structural validation, link checks, and human or model judgment. Describe which private fields remain in working files. |
| Rendering, revisions, and failure behavior | KPress HTML and PDF, authored Markdown, optional approved data downloads, and stable navigation. Safe replacement after successful rebuild, dependent rechecks, and preservation of the last usable edition. Optional authorized GitHub Pages publication and fallback behavior. |
| Packaging, acceptance, and ownership | One canonical bundle, host installation, compatible tool pins, how to run tests and the pilots, release gates, and what each upstream owner maintains. |

Describe implemented behavior and its current limits.
Put new work plans in tbd and PRs.
Use a compact flow diagram if it clarifies the handoffs.
Keep detailed operating instructions in the recipes and dedicated runbooks, and update
the design when public behavior or contracts change.

## Implement and Verify in Order

| Increment | Deliverable and acceptance |
| --- | --- |
| **1. Repo, package, and install** | Land the copied bundle, durable design, README, and initial package checks. Validate names, frontmatter, links, expected files, and license/provenance. Test rejection of a missing referenced file. Discover and invoke the real skill in clean Codex and Claude Code projects without the source checkout. Test a narrow recipe with no KPress install and a nearby request that should use a smaller skill. |
| **2. Evidence and revision** | Implement the Softschema contracts and run manifest from the plan. Run extraction and evidence checks on a small Paper 1 slice. Use software-only and Lean-only fixtures to check exact routes, source versus observed behavior, declaration scope, and assumptions. Exercise a source change and an editorial-guidance change, including transitive invalidation and recovery after a failed rebuild. |
| **3. Explain, review, and assemble companion views** | Run the newcomer read and expert correctness audit on one draft, repair and retest, then check citations and crosswalks. Let the expository presentation review run with or after the final evidence audit and recheck changed targets. Generate a cited glossary, critical review, default FAQ, and crosswalk when called for. Preserve evidence and exact claim scope across views. |
| **4. Build and inspect local editions** | Use a tested KPress pin. Build tabbed HTML, Markdown, PDF, and approved data from the same inputs. Check deep links and final PDF link annotations, phone and wide layouts, themes, static visual fallbacks, and the absence of private data. Exercise an opt-out that omits FAQ navigation and files. Stage the optional Pages path locally at a project base path. |
| **5. Pilots and release** | Rebuild a complete Paper 1 package and run a PDF-first methods or engineering explainer from another domain. Retain the exact sources, commands, checks, limits, and edition identifiers. Complete the [plan’s acceptance matrix][tests] and record host discovery and tested pins before preparing v0.1.0. Use a tagged archive and short release notes once authorized. |

The core workflow needs several explicit acceptance controls.

- **Evidence and uncertainty.** Validate supported record fields structurally and use
  separate checks for ID uniqueness, reference integrity, and claim-to-source support.
  Distinguish a resolving URL from an evidentiary match.
  Record commit-pinned code links, Lean declaration and module locators, source
  revision, and the result of each check.
  Batch routine citation checks by source revision where useful, with verdicts per check
  and strong review of consequential cases.
  Keep import edges distinct from proof dependencies.
  Run repository code or Lean commands only in an authorized isolated environment, and
  report what remains source-inspected.
- **Review and reader tests.** Give the newcomer and expert the same draft and trace
  their findings to the same scoped claim.
  Test whether a new reader can acquire missing prerequisites and apply the argument,
  and whether an expert reaches the exact statement and evidence.
  Record the actual reviewer method.
  Use an authoritative citation and a short account of its relevance for extended
  optional material. A central missing premise or correctness defect remains a release
  issue.
- **FAQ, glossary, and private work.** Use the FAQ’s four explicit states and cite even
  the supported portion of an incomplete answer.
  Publish approved reader-safe wording only.
  Exercise an open question and a source revision that changes its status without
  changing its anchor.
  Use the same properly emphasized definition sentence in the full glossary, print, and
  any preview. Run actual route, bundle, and private-data checks, including a sentinel in
  a private clarification.
- **Presentation and reruns.** Verify that a first visit exposes the learning and expert
  paths and a returning reader can recover a result by title or deep link.
  Use the same visual question to check its web and static versions.
  Reconcile every prior result against a new source revision and retain the old output
  until a complete replacement passes.
- **Release evidence.** Record deterministic tool and fixture checks separately from
  editorial model runs, actual host discovery, and optional human review.
  List observed outputs, tested revisions, remaining limits, and explicit deferrals.
  A copied directory passing a schema or link check does not establish a host invocation
  or a successful full explainer run.

The new repo owns practice-oriented fixtures and verification of its KPress upgrades.
Send reusable renderer behavior to KPress, generic record tooling to Softschema, and
broadly applicable editorial improvements to Practical Prose when pilots show a gap.
Keep deployment, publication style, and content with the adopter.
Do not make the first skill release depend on unshipped shared previews or an unreleased
KPress feature.

[thinking-pr]: https://github.com/jlevy/thinking/pull/9
[plan]: https://github.com/jlevy/thinking/blob/72f174710f53b79d5505b7a32a261c66ca357631/docs/project/specs/active/plan-2026-12-01-ultimate-explainer-skill.md
[copy]: https://github.com/jlevy/thinking/blob/72f174710f53b79d5505b7a32a261c66ca357631/docs/project/specs/active/plan-2026-12-01-ultimate-explainer-skill.md#implementation-ready-skill-copy
[tests]: https://github.com/jlevy/thinking/blob/72f174710f53b79d5505b7a32a261c66ca357631/docs/project/specs/active/plan-2026-12-01-ultimate-explainer-skill.md#testing-strategy
[review]: review-2026-12-01-ultimate-explainer-skill.md
[paper1]: https://github.com/jlevy/thinking/pull/10
[paper1-style]: https://github.com/jlevy/thinking/blob/c3fed5895e418f0148ac0fb329f2ce023243823a/explorations/homotopical-encryption/design-system.md
[kpress]: https://github.com/jlevy/kpress/releases/tag/v0.3.13
[kpress-design]: https://github.com/jlevy/kpress/pull/93
[kpress-handoff]: handoff-2026-12-01-kpress-v0-4-0.md
[pp-license]: https://github.com/jlevy/practical-prose/blob/ec876e5deafea7c2171c58dc89400a12dca58c3a/LICENSE
[pp]: https://github.com/jlevy/practical-prose
[common-doc]: https://github.com/jlevy/practical-prose/blob/main/docs/common-doc-guidelines.md
[pp-skills]: https://github.com/jlevy/practical-prose#agent-skills
[softschema]: https://github.com/jlevy/softschema/blob/main/docs/softschema-spec.md
[agent-skills]: https://agentskills.io/specification

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
