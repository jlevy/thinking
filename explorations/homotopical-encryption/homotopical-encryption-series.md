---
title: "Homotopical Encryption"
description: "A reading series on private Hodge recovery, checked encrypted transfers, and Reed–Solomon proximity."
research_date: 2026-12-01
last_updated: 2026-12-01
---
# Homotopical Encryption

A ledger can record that seven units changed hands.
A recipient who wants to open the accompanying encrypted message has another question.
Which bytes did the owner authorize?
Chloe van der Vlugt’s three papers give different pieces of an answer.
One defines recovery from encrypted data.
Another follows a named record through an authorized transfer.
The third studies what a randomized check can tell us about a coded payload.[^series]

## Paper 1 — Recovering the Message

A public observation can be compatible with more than one private geometry.
The first explainer starts with a point, two hidden lines, and two possible messages.
It builds up to the Hodge projection that selects the message for the operative
presentation and distinguishes that recovery problem from closest-vector complexity and
from the secrecy claims of the specific sampler.

[Read the Paper 1 explainer](homotopical-encryption-paper1-explainer.md)

## Paper 2 — Keeping the Transfer Tied to the Record

An exact component can stay fixed while the full ciphertext changes.
The second explainer follows a transaction that names both, then separates what the
signed intent authorizes, what the packet checker accepts, what storage returns, and
what the recipient can recover.
Its seven-unit example uses a catalogue amount and exercises the checker with fixture
bytes.

[Read the Paper 2 explainer](homotopical-encryption-paper2-explainer.md)

## Paper 3 — Testing the Coded Payload

One optional Paper 2 check combines two finite-field columns using a random multiplier.
Paper 3 analyzes when such a combination can conceal disagreement with a Reed–Solomon
code. Its systematic cochain layout relates modular exactness to code membership.
Other comparisons, including a comparison with a Euclidean Hodge residual, require
additional hypotheses.[^metrics]

[Read the original Paper 3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper3/main.pdf)

## Source Notes

[^series]: [The author’s map of the three manuscripts](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/README.md#L144-L154)
    and
    [Paper 2’s motivation](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/sections/coupled-construction.tex#L24-L54).

[^metrics]: [Paper 2’s optional scalar check](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/sections/coupled-construction.tex#L321-L373)
    and
    [Paper 3’s distance comparison](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper3/sections/07-application-interface.tex#L1-L20).

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
