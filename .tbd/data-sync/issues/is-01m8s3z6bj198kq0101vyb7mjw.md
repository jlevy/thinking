---
type: is
id: is-01m8s3z6bj198kq0101vyb7mjw
title: Keep rapid footnote changes working during tooltip teardown
kind: bug
status: closed
priority: 2
version: 4
labels: []
dependencies:
  - type: blocks
    target: is-01m8s3c53p6nr27jbe61z8h980
parent_id: is-01m8s38gz1x85rr7hjgh9f7qhb
created_at: 2026-12-01T15:35:58.576Z
updated_at: 2026-12-01T15:43:09.447Z
closed_at: 2026-12-01T15:43:09.445Z
close_reason: "Fixed on KPress PR #89 and verified rapid note switching in Chrome and WebKit."
resolution: null
duplicate_of: null
---
Fix a reentrant removal when a touched tooltip closes and another note is opened before its close transition finishes.
