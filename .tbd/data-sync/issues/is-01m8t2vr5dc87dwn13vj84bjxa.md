---
type: is
id: is-01m8t2vr5dc87dwn13vj84bjxa
title: Fix the Paper 1 example redirect for Pages staging
kind: bug
status: closed
priority: 2
version: 3
labels: []
dependencies:
  - type: blocks
    target: is-01m8t21s2mthksaefjnxa2bnyz
review: null
created_at: 2026-12-02T00:35:51.596Z
updated_at: 2026-12-02T00:40:36.892Z
closed_at: 2026-12-02T00:40:36.891Z
close_reason: "Merged in Thinking PRs #11 and #12. The final Pages staging and live checks passed, including the old example route and the simplified title links."
resolution: null
duplicate_of: null
---
Pages run 46780044250 failed because generated recovery-demo.html omitted the explicit head where staging injects noindex. Emit a complete document, run the exact staging step against the published bundle, and verify the live redirect.
