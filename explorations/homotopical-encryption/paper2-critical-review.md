---
title: "Critical Review of Homotopical Encryption Paper 2"
description: "What the transfer specification proves, what the fixture exercises, and where deployment would need stronger evidence."
research_date: 2026-12-01
last_updated: 2026-12-01
---
# Critical Review of Homotopical Encryption Paper 2

The review uses the 13-page manuscript at revision eac922d4, the corresponding Lean
sources, and the upstream build records.
The bounded manuscript is the source of the claims reviewed here.
The author’s longer inventory also describes interfaces and possible
applications.[^source-scope]

## What Supports the Central Claims

The checker’s clearest contribution is that acceptance relates the processed packet to
one precisely named object and derives a particular successor state.
The owner intent carries the manifest root, the packet must match the expected intent,
and the accepted history retains the manifest.
Under the configured authorization and payload-soundness contracts, the update consumes
the active input, creates the new output with the same asset and amount, and rejects use
of that input from the successor.
This property concerns a specified state transition.
Agreement on which successor becomes authoritative is a separate consensus
problem.[^state]

The seven-unit fixture is a good check of control flow and serialization.
Its amount comes from a catalogue entry.
The exact payload is zero and the ciphertext slot contains the three fixture bytes 3, 8,
and 13. The fixture uses a byte-sum digest and a signature and proof checker supplied by
the test. The manuscript reports a 3,524-byte packet.
The independent source audit inspected what the test asserts, including acceptance,
manifest substitution, and two replay cases.
Upstream CI compiled the protocol and manuscript and ran a separate byte-recovery
example. The pinned workflow does not exercise the owned-transfer fixture.[^fixture]

The explainer’s cochain and scalar-fold figures have separate arithmetic checks.
The small fold example enumerates all 25 affine words, their 625 ordered pairs, and all
five challenges over the integers modulo five.
[Exact results](figures/data/paper2-examples.json) ·
[Replay source](figures/data/replay-paper2-examples.py)

## Where Claims Need Their Conditions

**Authenticated storage starts with a trusted name.** A digest can identify the expected
bytes if the reader learned that digest from an authenticated context.
A directory binds identifiers and digests.
Checking a file against a digest the storage server itself selected gives a weaker
property. The restart and history interfaces require a trusted pin or starting state.
Cooperation by local writers and atomic rename do not establish power-loss durability or
global consensus.[^storage]

**The two security profiles answer different questions.** The raw-root experiment bounds
fresh forgery of the full signing input by a sum of terms involving the backend and the
experiment. The nonce-bearing release experiment bounds exact message recovery for a
single fresh-sign sample.
Its simulation has to preserve the joint view, including the hidden sampled target and
live byte-oracle cache.
The work of establishing those bounds for an actual backend remains open.
Public resource IDs and direct digest lookups also reveal information outside the
message-recovery event.[^security]

**The scalar check has its own scope.** The retained intent fixes the pair and radius
before a single uniform challenge.
The verifier reads all 4,096 entries of the fold and still requires the original packet
check. Its error bound is the bad challenge fraction for the fixed pair.
The value 1/12,289 applies to the specified diagonal example, with an otherwise
accepting packet and the stated radius.
An implementation must enforce the one-draw rule for each retained attempt.[^scalar]

## What Would Establish Practical Value

A conventional baseline would use authenticated encryption for the payload, a signed
manifest naming the action and complete ciphertext bytes, and a proof relation
expressing the same authorization and state transition.
Content-addressed file systems already illustrate the digest-based lookup step.
Proof-carrying data is an antecedent for attaching evidence of compliance to carried
data. The project’s distinctive claim concerns how private geometry enters recovery and
transports message coefficients between presentations while the protocol retains the
original record’s identity.[^precedents]

A comparison could ask whether that transport relation enables a change of presentation
the baseline cannot express as cleanly, or reduces proof, coordination, or
re-authorization costs for the same task.
Measure the authenticated data and proof bytes, prover and verifier work, availability
requirements, and the additional information released by repeated use.
The manuscript gives the relations for setting up that test.
Its proposed private trade has further routing, escrow, and communication
assumptions.[^application]

## Source Notes

[^source-scope]: [Bounded manuscript](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/construction.pdf)
    and
    [the author’s working inventory](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/DRAFT.md#L1-L24).

[^state]: [Accepted update, state theorem, and recipient scope](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/sections/owned-transfer.tex#L17-L71)
    and
    [remaining consensus and lifecycle obligations](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/README.md#L50-L59).

[^fixture]: [Fixture configuration and assertions](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Transfer/Owned/DemoFixture.lean#L69-L185),
    [manuscript report of execution](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/sections/owned-transfer.tex#L73-L89),
    [the CI workflow and its selected executable](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/.github/workflows/ci.yml#L21-L47),
    and
    [the run at the reviewed revision](https://github.com/what-social-construct/homotopical-encrypt/actions/runs/46356695423).

[^storage]: [Storage and trusted-root interfaces](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/sections/coupled-construction.tex#L83-L149)
    and
    [the local publication model](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Storage/CellDirectory/Persistence.lean#L9-L60).

[^security]: [Full-ciphertext forgery bound](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Transfer/PathSignature/NativeSecurity.lean#L374-L387),
    [joint-prefix recovery bound](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Transfer/PathSignature/NativeCommittedRelease/Simulation.lean#L146-L171),
    and
    [distinguishing public resource IDs](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Transfer/Confidentiality.lean#L117-L151).

[^scalar]: [Sampled check on the retained pair](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/sections/coupled-construction.tex#L321-L373).

[^precedents]: [Benet, *IPFS — Content Addressed, Versioned, P2P File System*](https://arxiv.org/abs/1407.3561),
    [Chiesa and Tromer, *Proof-Carrying Data and Hearsay Arguments from Signature Cards*](https://cs-people.bu.edu/tromer/papers/pcd.pdf),
    and
    [Paper 2’s use of transport](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/sections/coupled-construction.tex#L150-L174).

[^application]: [Author’s proposed private-trade example](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/README.md#L114-L146).

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
