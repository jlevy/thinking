---
title: Critical Review of Homotopical Encryption Paper 1
description: Evidence, boundary cases, and research tests for the hidden Hodge operator construction
research_date: 2026-11-30
last_updated: 2026-12-01
---
# Critical Review of Homotopical Encryption Paper 1

*Source review November 30, 2026. Verification and editorial revision December 1, 2026.
Manuscript revision `eac922d4`.* [Paper 1][paper] ·
[First-principles explainer](homotopical-encryption-paper1-explainer.md) ·
[Lean crosswalk](lean-crosswalk.html)

## Observations and Verification

The public CI run at the reviewed revision built the Lean development, checked the
coupled closest-vector reductions, and ran the native byte-recovery examples.
Its manuscript job built Paper 1. A separate Palomar preflight passed the comparator and
challenge-provenance checks for the 16-statement **Mechanism** selection.
The mechanical report identifies the exact commit and its selected challenge and
solution modules. This review inspected source and those public records, and checked the
finite examples below independently.
The Lean execution evidence comes from the upstream runs.[^verification-runs]

The checked proposition families answer distinct questions.
The compiler and comparator can verify that a solution proves a formal statement.
A reader still has to ask whether that statement represents the intended observation,
sampling law, and success event.
The mechanical report records acceptance by Lean, NanoDa, and Con-Ron, using `propext`,
`Quot.sound`, and `Classical.choice` as permitted axioms.
It also flags the size of the challenge file as a review burden and records agent
review. For example, the selected public-class statement exhibits a strict cochain
isomorphism and equal nonzero-degree tests.
The typed Helfer statement is separately present in the canonical development.
The comparator’s finite adaptive query tree and the canonical VCVio program are also
separate formulations.[^formal-scope]

| Claim | Direct evidence | Boundary |
| --- | --- | --- |
| Projection recovers the encoded integer message | The orthogonal decomposition and exact rational decoder agree on canonical samples. | The recipient has the operative matrix, metric, and encoding.[^byte-proof] |
| One bare ciphertext leaves all messages equally likely | The fresh-sign formula is a reversible encoding of a uniform one-time mask. | This requires a fresh independent uniform key. An exact guessing rate of $2^{-n}$ also uses a uniform $n$-bit message.[^one-use-proof] |
| Releasing the operator commitment preserves the stated one-use bound | The shared-random-oracle proof accounts for adaptive post-release queries and the two honest digest calls. | It is a classical random-oracle experiment with an empty cache. The concrete-hash argument has a separate hiding premise.[^oracle-models] |
| The unrestricted supplied-lattice decision problem is NP-complete | The manuscript reduces binary SUBSET SUM to a squared-distance threshold. Lean checks instance equivalence and bounded certificate facts. | The class-level Lean statement takes SUBSET SUM hardness and polynomial-time machines for the encoded reduction and verifier as premises. It concerns arbitrary supplied integer couplings.[^decision-proof] |

### Exact-Arithmetic Replay

The local replay uses integer and rational arithmetic.
Run `python3 replay-paper1-checks.py` to print the data.
Its inputs are the finite ranges described below.
It checks the formulas and examples for those inputs.
The pinned theorem statements cover their own general cases.
Byte parsing, the Lean builds, and the random-oracle results have separate upstream
evidence.

[Replay source](figures/data/replay-paper1-checks.py) ·
[Exact data](figures/data/paper1-checks.json) ·
[Structured claim audit](figures/data/claim-audit.yaml) ·
[Audit schema](figures/data/claim-audit.schema.json)

- All 27 triples in the scalar integer-box sampler produce 13 distinct information and
  parity pairs. In six fibers more than one coefficient is possible.
  Summing the largest coefficient multiplicity in each fiber gives 21 correct guesses
  out of 27. This independently reproduces the printed predictor’s score and shows that
  it is optimal for the bare cochain in that scalar experiment.
  Independent exact-opening coordinates do not change the posterior.
  At $(1,1)$ the compatible targets have multiplicities two and one, so the posterior of
  the more likely target is $2/3$.[^scalar-box]
- For one through four fresh-sign bits, enumeration checked all 340 key–message pairs.
  For every public mask it grouped the compatible targets by a prefix of the key, the
  number of positive key signs, and a test for one specified key.
  The optimum is the sum of the maximum target multiplicity in each observation bucket,
  divided by the total pair count.
  At two bits a one-sign disclosure and a single-key test both give $1/2$ average
  success despite bucket sizes $(2,2)$ and $(1,3)$.[^finite-disclosure]
- All 16 key–message pairs for the two-bit example with $A$ having rows $(1,1)$ and
  $(1,-1)$ give four ciphertexts.
  Each has four distinct harmonic targets.
  The replay also checks the manuscript’s concrete ciphertext with exact opening $a=3$.
  The minimum squared CVP cost is 21 for every compatible basis, with a next cost of 24.
  The test exhausts each candidate coefficient in $[-3,3]^2$. The paper’s Gram identity
  establishes the gap over the full lattice.[^two-bit]
- The integer cochain $(0,0,1)$ projects to coefficient $0$ for $B=[0]$ and $1/2$ for
  $B=[1]$. The canonical bytes therefore belong to the first private language but fail
  the membership check in the second.
  The replay checks the coefficient condition with rational arithmetic.
  The pinned Lean executable exercises the codecs.[^bytes-replay]
- The range gate with bound $2$ and three digits per side accepts two pairs without a
  bounded integer lift at $p=7$, including $(S^+,S^-)=(5,6)$. At $p=17$, which satisfies
  the theorem’s digit bound for this wire, enumeration finds no such pair.
  This checks only the one-wire range equations.[^field-replay]
- For each scalar $B,a,z,u$ between $-2$ and $2$, exact rational elimination recovered
  the original coordinates.
  Reassembly at each scalar $C$ between $-2$ and $2$ and another projection preserved
  $z$ in all 3,125 transports.
  These are finite checks of the coordinate identities.
  The general proofs use the positive-definite matrix
  $I+B^{\mathsf T}B$.[^transport-replay]
- The parity-target reduction agreed with SUBSET SUM on 416 instances with three weights
  from 0 through 3 and targets from 0 through one beyond their sum.
  The distance formula gives a stronger explanation than the sample count.
  Any integer coefficient outside $\{0,1\}$ already pushes its term above the allowed
  baseline.[^decision-replay]

### Crosswalk Coverage

The [Lean crosswalk](lean-crosswalk.html) indexes 20 claim groups from the four numbered
sections.
Each group points to the manuscript and named Lean declarations, identifies its
scope, and links back to the relevant teaching passage.
The structured record retains those pointers for review.
A source link locates a statement, and an upstream run records acceptance at the pinned
revision. The local arithmetic replay covers only the named finite checks.
The class-level machine premises, the fixed-hash hiding premise, and hypothetical uses
in a deployed protocol are visible gaps between those kinds of evidence.

## Judgment on the Claims

**The operative annotation is part of the problem.** On a generated fresh-sign
ciphertext, every admissible sign key has a legitimate compatible message and harmonic
point.
A task that accepts *any* compatible answer can therefore succeed on every sample.
The paper instead scores whether the decoder names the point selected by the key
actually sampled. That is a more demanding target even for a decoder with unlimited
computation and all candidate nearest points.
This is why the statement about recovery cannot be repurposed as an ordinary worst-case
hardness claim.
Compare the witness parameter of `IsOperativeSolution` with the universal
quantification of `SolverExactOnOperativeTarget`.[^operative-target]

**The semantic data have an independent compatibility requirement.** The interface
assumes that the public classifier can be read as a function of the Hodge operator.
This is a separate condition from homotopy invariance of closed tests.
For an example, take one real coordinate in each of degrees zero, one, and two.
The adjacent maps $(\delta_0,\delta_1)=(I,0)$ and $(0,I)$ both give the same degree-one
Laplacian $I$. Their nonzero cohomology lies in degree two and degree zero,
respectively. A single degree-one operator therefore cannot determine which of those
tests is true. In the paper’s fixed-size coupled family, all admitted matrices give the
same theory, and the formal construction proves the required compatibility for that
family.[^classifier-realization]

The admitted domain is important in reading the canonical Lean classifier.
It maps arbitrary ambient matrices outside the constructed family to the empty set.
When there are zero information columns, the sole admitted operator already has that
label and a trivial kernel.
The unadmitted zero matrix receives the same label and has a full kernel.
Raw matrix fibers can therefore look ambiguous where the realized representative fiber
has just one member.
The paper’s recovery instance quantifies over realized witnesses.
An interface exposing raw fibers could use an admitted operator subtype or a separate
value for unrecognized matrices.[^classifier-fibers]

**The two extra queries are part of the analysis budget.** The proofs count the honest
credential and ciphertext digests along with the decoder’s $Q$ byte-oracle calls.
The formats put these two digests in domains distinct from the operator commitment.
With zero decoder queries, the three oracle values at the canonically distinct addresses
are independent random values conditional on the sampled inputs.
In that case the committed transcript has exactly the bare mask’s message independence.
This is a deduction from the experiment and its domain separation.
The published theorem uses the more general $(Q+2)2^{-256}$ upper allowance.
A tighter positive-query result would have to track the addresses the adaptive decoder
actually asks for.[^oracle-budget]

The necessary query budget for certain recovery gives no guarantee of recovery at a
particular budget.
In the idealized hash experiment, two distinct compatible openings can
receive the same finite digest.
On such an event, even a complete table of oracle values can leave the actual opening
ambiguous.[^oracle-certainty]

## Interpretation of the Geometry and Prior Work

Homotopy gives a way to choose the structure the public parties agree on.
Hodge theory gives a second choice, the representative selected by the operative metric.
A simple example puts those choices apart even without changing the cochain maps.
Let the exact vectors be the horizontal axis and let every point be closed.
Cohomology records the vertical coordinate $y$. Under the ordinary dot product its
harmonic representative is $(0,y)$. Under the positive-definite inner product with Gram
matrix having diagonal entries 1 and off-diagonal entries $1/2$, orthogonality to the
horizontal axis requires $x+y/2=0$. The same cohomology class now has representative
$(-y/2,y)$. The source’s coupled construction fixes the Euclidean metric and varies the
adjacent maps. Both examples show why agreement on the quotient and agreement on an
embedded projection are different mathematical requirements.[^hodge-metric]

The integral structure places an additional constraint on changing the metric.
Give the same example a Gram matrix with diagonals 1 and 3 and off-diagonals $\sqrt{2}$.
The determinant is 1, so this still defines a positive-definite inner product.
Its harmonic line is $x+\sqrt{2}y=0$. The only integer point on it is the origin, even
though first cohomology remains one-dimensional.
A richer family would therefore have to prove that its proposed metrics preserve enough
integer points to encode messages.[^hodge-integers]

The nearest cryptographic precedents move the public/private boundary in other ways.
McEliece gave the sender an encoding matrix derived from a structured error-correcting
code and kept the efficient decoding structure private.
Goldreich, Goldwasser, and Halevi proposed public and secret bases for the same lattice,
with easier decoding in the private basis.
Nguyen’s cryptanalysis of the original GGH encryption proposal showed why the security
of the resulting ciphertext distribution must be examined separately from the worst-case
cost of general CVP. Van der Vlugt’s construction places the ambiguity in *which
embedded lattice was used*. Its concrete one-use secrecy can be accounted for by the
pad, so the relevant comparison with these predecessors is how the public interface
treats private geometry.[^precedents]

## Implications and Tests for Future Work

The next mathematical question is whether the equivalence can carry a public invariant
that a protocol genuinely needs.
In the fixed-size family, the cohomology tests return the same label for every admitted
matrix. A stronger example would state a public test with a concrete role, exhibit
distinct admissible classes, and measure how the test changes recovery within each
class. The existing one-time-pad construction gives a baseline where the answer is
already known.[^public-invariant]

A practical comparison would assign the same authenticated storage or transfer task to
the Hodge proposal and to an encrypted record with a conventional authenticated format
and proof relation. The comparison would count fresh key bits, public bytes,
key-distribution traffic, verification work, and any extra information from repeated
transcripts. Which operation does the geometric transport make easier, and what is the
evidence? The mathematical transport identity is an input to that test.
It supplies no public switch key on its own.[^transport-protocol]

A public-key or post-quantum claim would be a different research result.
It would need an honest key-establishment interface, an efficiently samplable instance
distribution, and a security argument under a named assumption or quantified adversary
model. The recent AI-assisted lattice papers make the distinction between asymptotic
hardness and concrete parameters particularly visible.
CIRG found an asymptotic improvement for certain structured-lattice problems and a much
higher cost than known methods at the standardized ML-KEM and ML-DSA parameters.
An alternative design should explain which assumptions it actually replaces and why its
performance and security estimates apply at its chosen settings.[^research-directions]

## Source Notes

[^verification-runs]: [CI build and execution](https://github.com/what-social-construct/homotopical-encrypt/actions/runs/46356695423/job/141642364171),
    [Manuscript build](https://github.com/what-social-construct/homotopical-encrypt/actions/runs/46356695423/job/141642363940),
    [Palomar verification job and report](https://github.com/what-social-construct/homotopical-encrypt/actions/runs/46356722861/job/141642510967).

[^formal-scope]: [Mechanical report artifact](https://github.com/what-social-construct/homotopical-encrypt/actions/runs/46356722861/artifacts/15348871861),
    [Selected public-class statement](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Palomar/PaperOne/Mechanism/Challenge.lean#L129-L140),
    [Canonical class proof](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledSemantics.lean#L262-L294),
    [Formalization scope](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Palomar/PaperOne/Mechanism/formalization.yaml#L68-L78).

[^scalar-box]: [Paper 1, scalar sampling diagnostic](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L435-L457).

[^finite-disclosure]: [Finite disclosure](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L501-L535),
    [Smith, conditional vulnerability](https://cs.au.dk/~askarov/lbs-course/2017/reading/fossacs09.pdf#page=10).

[^two-bit]: [Paper 1, Propositions 4.10–4.11](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L554).

[^bytes-replay]: [Paper 1, byte recovery](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L253-L345).

[^field-replay]: [Paper 1, finite-field refinement](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L346-L402).

[^transport-replay]: [Paper 1, Propositions 3.4–3.6](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L183-L312).

[^decision-replay]: [Paper 1, Corollary 4.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L207-L241).

[^operative-target]: [Lean operative-solution contract](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP.lean#L519-L572),
    [Paper 1, recovery comparison](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L554).

[^classifier-realization]: [Typed realization](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex#L89-L154),
    [Coupled classifier in Lean](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledSemantics.lean#L262-L294).

[^classifier-fibers]: [Ambient classifier](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledSemantics.lean#L262-L294),
    [Realized witness](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP.lean#L519-L572).

[^oracle-budget]: [Paper 1, canonical commitment](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex),
    [Shared-oracle proof](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex#L4-L75),
    [Comparator challenge’s byte domains](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Palomar/PaperOne/Mechanism/Challenge.lean#L489-L503).

[^oracle-certainty]: [Certainty theorem](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Palomar/PaperOne/Mechanism/NativeOracle.lean#L22-L48).

[^hodge-metric]: [Hansen and Ghrist, Theorem 3.1](https://arxiv.org/pdf/1808.01513#page=10),
    [Paper 1, fixed metric and graph lattice](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L23-L122).

[^hodge-integers]: [Paper 1, intrinsic lattice and adjoint integrality](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L23-L122).

[^precedents]: [McEliece’s original proposal](https://ntrs.nasa.gov/api/citations/19780016269/downloads/19780016269.pdf#page=123),
    [Goldreich, Goldwasser, and Halevi](https://people.csail.mit.edu/shaih/pubs/ggh97a.html),
    [Nguyen’s subsequent analysis](https://www.di.ens.fr/~pnguyen/pub_Ng99.htm),
    [Paper 1, §4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L554).

[^public-invariant]: [Paper 1, typed classifier](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex#L89-L154),
    [Finite disclosure](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L554).

[^transport-protocol]: [Paper 1, transport](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L183-L312),
    [Paper 2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/construction.pdf).

[^research-directions]: [Paper 1, open problems](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/README.md#next-mathematical-work),
    [CIRG assessment](https://cirg.org/statements/1/).

[^byte-proof]: [Exact byte recovery](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L253-L345).

[^one-use-proof]: [Fresh-sign recovery](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L554).

[^oracle-models]: [Fixed-hash and oracle models](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex)
    and
    [the oracle theorem](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex#L4-L75).

[^decision-proof]: [Complexity theorem in Lean](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledCVPComplexity.lean#L124-L142).

[paper]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/main.pdf

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
