---
type: is
id: is-01m8t175zjthaq7xeghmdw44mn
title: Move the one-bit recovery example into the Paper 1 explainer
kind: task
status: closed
priority: 2
version: 3
labels: []
dependencies: []
created_at: 2026-12-02T00:07:09.041Z
updated_at: 2026-12-02T00:07:10.205Z
closed_at: 2026-12-02T00:07:10.203Z
close_reason: Inline example and static fallbacks verified
resolution: null
duplicate_of: null
---
Put the existing interactive recovery example at Figure 1. Preserve static print and offline rendering, centered reading width, and old-route access through a direct forward.

## Notes

Local Paper 1 revision b713cf662cb062ce44a1e5c586178abbe2c78587. Chrome and WebKit passed all six input combinations at phone and desktop widths, keyboard radio selection, unchanged reading measure, forwarding, and the no-script fallback. Print and standalone use the original drawing. Astra supplied a separate visual shortlist.
