<!-- Reader view of glossary.yaml. Update the structured record before editing this view. -->

# Glossary for Homotopical Encryption

Terms and notation for Chloe van der Vlugt’s *Homotopical Encryption*. The
[explainer](homotopical-encryption-paper1-explainer.md) introduces them in the order the
construction needs them.
Entries labeled *Paper usage* define conventions or results specific to the manuscript.
[Paper 1, revision `eac922d4`](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/main.pdf).

**Source review and last update** December 1, 2026.

- [Cellular Cochains and Hodge Geometry](#cellular-cochains-and-hodge-geometry)
- [Public Class and Hidden Witness](#public-class-and-hidden-witness)
- [Coupled Construction and Encodings](#coupled-construction-and-encodings)
- [Privacy and Integrity](#privacy-and-integrity)
- [Nearest Points, Complexity, and Verification](#nearest-points-complexity-and-verification)

## Cellular Cochains and Hodge Geometry

### Signed Incidence

The integer coefficient with which a lower-dimensional cell enters the boundary of a
higher-dimensional one.
Paper 1 requires the signed sum along vertex–edge–face incidences to vanish and works
with algebraic incidence data.

See [Cellular Sheaf](#cellular-sheaf), [Coboundary](#coboundary).

[Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §2.1](https://arxiv.org/html/1808.01513v2).

### Cellular Sheaf

A vector space on each cell and a compatible linear map along each face-to-coface
inclusion. Paper 1 uses the algebraic version on signed incidence data.
A general regular CW realization would require additional data.

See [Stalk](#stalk), [Restriction Map](#restriction-map).

[Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §2.2](https://arxiv.org/html/1808.01513v2).

### Stalk

The vector space assigned to one cell.
The coupled family uses scalar edge and face stalks with standard integral coordinates.

See [Cellular Sheaf](#cellular-sheaf), [Restriction Map](#restriction-map).

[Paper 1, §3.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex),
[Hansen and Ghrist, §2.2](https://arxiv.org/html/1808.01513v2).

### Restriction Map

A map $R_{c\to c'}$ carrying local data from a lower-dimensional cell to a
higher-dimensional incident cell in the paper’s convention.
The two maps along $v\prec e\prec f$ compose to $R_{v\to f}$.

See [Stalk](#stalk), [Signed Incidence](#signed-incidence).

[Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §2.2](https://arxiv.org/html/1808.01513v2).

### Cochain

An assignment of one stalk vector to each cell of a given degree.
The degree-one cochain space is the direct sum of the edge stalks.
Paper 1 compares different degree-one spaces in common Euclidean coordinates $V$.

See [Stalk](#stalk), [Coboundary](#coboundary).

[Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §2.2.2](https://arxiv.org/html/1808.01513v2).

### Coboundary

The linear map $\delta_j$ from degree-$j$ to degree-$(j+1)$ cochains, formed by adding
the restriction maps with their incidence coefficients.
Adjacent maps satisfy $\delta_{j+1}\delta_j=0$.

See [Cochain](#cochain), [Cohomology](#cohomology).

[Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §2.2.2](https://arxiv.org/html/1808.01513v2).

### Kernel and Image

The kernel $\ker T$ consists of inputs that map to zero.
The image $\operatorname{im}T$ consists of possible outputs.
The relation $\ker T^*=(\operatorname{im}T)^\perp$ connects these constructions.

See [Adjoint](#adjoint), [Orthogonal Projection](#orthogonal-projection).

[Paper 1, Proposition 1.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §3.2.1](https://arxiv.org/html/1808.01513v2).

### Cohomology

The quotient $H^j=\ker\delta_j/\operatorname{im}\delta_{j-1}$. It records cochains
satisfying the next constraint while identifying those whose difference is an output of
the previous coboundary.

See [Coboundary](#coboundary), [Harmonic Cochain](#harmonic-cochain),
[Closed Test](#closed-test), [Closed Cochain](#closed-cochain).

[Hansen and Ghrist, §2.2.2 and Theorem 3.1](https://arxiv.org/html/1808.01513v2),
[Paper 1, Definition 2.8](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex).

### Adjoint

The map $T^*$ characterized by $\langle Tv,w\rangle=\langle v,T^*w\rangle$. Its matrix
is the transpose $T^{\mathsf T}$ in real orthonormal coordinates.
It depends on the chosen inner products.

See [Hodge Laplacian](#hodge-laplacian), [Kernel and Image](#kernel-and-image).

[Hansen and Ghrist, §3.1](https://arxiv.org/html/1808.01513v2),
[Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex).

### Orthogonal Projection

The map $P_W$ sends a vector $b$ to the unique nearest point of the real subspace $W$.
The residual $b-P_Wb$ is perpendicular to $W$.

See [Harmonic Cochain](#harmonic-cochain),
[Closest Vector Problem](#closest-vector-problem).

[Paper 1, Definition 1.1 and Proposition 1.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Paper 1, Proposition 4.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Hodge Laplacian

The degree-one operator $\Delta=\delta_0\delta_0^*+\delta_1^*\delta_1$. The inner
product $\langle b,\Delta b\rangle$ sums the squared norms of $\delta_0^*b$ and
$\delta_1b$.

See [Adjoint](#adjoint), [Harmonic Cochain](#harmonic-cochain).

[Paper 1, §1 and Proposition 1.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §3.2.1](https://arxiv.org/html/1808.01513v2).

### Harmonic Cochain

A cochain in the kernel of the Hodge Laplacian.
In degree one it satisfies $\delta_0^*h=0$ and $\delta_1h=0$. Each cohomology class has
a unique harmonic representative for the chosen inner products.

See [Hodge Laplacian](#hodge-laplacian), [Cohomology](#cohomology).

[Paper 1, Definition 1.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, Theorem 3.1](https://arxiv.org/html/1808.01513v2).

### Exact and Coexact

An exact degree-one cochain is an image $\delta_0a$. A coexact degree-one cochain is an
image $\delta_1^*u$. The two image subspaces are perpendicular.

See [Adjoint](#adjoint), [Hodge Decomposition](#hodge-decomposition).

[Paper 1, Proposition 1.2 and §1.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §3.2.1](https://arxiv.org/html/1808.01513v2).

### Hodge Decomposition

The unique expression of a cochain as a sum of pairwise perpendicular harmonic, exact,
and coexact components.
The exact and coexact subspaces together make up the orthogonal complement of the
harmonic space.

See [Harmonic Cochain](#harmonic-cochain), [Exact and Coexact](#exact-and-coexact),
[Hodge Opening](#hodge-opening).

[Paper 1, Proposition 1.2 and §1.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §3.2.1](https://arxiv.org/html/1808.01513v2).

### Chordal Distance

A metric between equal-dimensional subspaces, here the Frobenius norm of their projector
difference divided by $\sqrt2$. The Frobenius norm squares and sums the entries, then
takes the square root.
In the fresh-sign family the squared distance is $4d/(1+d)^2$ times the number of sign
positions where the keys differ.

See [Orthogonal Projection](#orthogonal-projection),
[Fresh-Sign Profile](#fresh-sign-profile).

[Paper 1, Proposition 3.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Closed Cochain

A degree-$j$ cochain in $\ker\delta_j$, also called a cocycle.
It satisfies all next-degree constraints.
Since $\delta_j\delta_{j-1}=0$, each exact cochain is closed.
Harmonicity also imposes the adjoint constraint.

See [Cohomology](#cohomology), [Exact and Coexact](#exact-and-coexact),
[Harmonic Cochain](#harmonic-cochain).

[Paper 1, §1 and Proposition 1.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Hansen and Ghrist, §2.2.2 and §3.2.1](https://arxiv.org/html/1808.01513v2).

## Public Class and Hidden Witness

### Cochain Isomorphism

Invertible maps in each degree that commute with adjacent coboundaries.
They induce isomorphisms on cohomology.
A quasi-isomorphism induces isomorphisms on cohomology and may have noninvertible degree
maps.

See [Cohomology](#cohomology), [Closed Test](#closed-test), [Shear](#shear).

[Paper 1, Proposition 2.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex),
[Paper 1, Theorem 3.3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Homotopy Equivalence

Equivalence of models in the declared homotopical setting.
Paper 1 follows Helfer in using invariance of selected tests, and gives an explicit
cochain isomorphism between concrete coupled presentations.

See [Closed Test](#closed-test), [Cochain Isomorphism](#cochain-isomorphism).

[Helfer, Definition 7.1 and Theorem 12.3](https://arxiv.org/abs/1908.08944v2),
[Paper 1, Proposition 2.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex),
[Paper 1, Theorem 3.3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Closed Test

A property tested on a model without free input variables.
In Paper 1’s cochain realization each test asks whether one $H^j$ is nonzero.
The public theory is the set of selected tests the model satisfies.

See [Cohomology](#cohomology), [Public Classifier](#public-classifier).

*Paper usage.*
[Paper 1, Definition 2.8 and Proposition 2.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex),
[Helfer, Theorem 12.3](https://arxiv.org/abs/1908.08944v2).

### Public Classifier

The map $\pi$ assigning a label $\alpha$ to each presentation from its selected tests.
Its fiber $\pi^{-1}(\alpha)$ is the set of presentations with that label.
Invariance gives equal labels for equivalent presentations.
Completeness for the declared equivalence gives the reverse implication.

See [Closed Test](#closed-test), [Hidden Hodge Witness](#hidden-hodge-witness).

*Paper usage.*
[Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Paper 1, Definitions 2.5 and 2.8, Proposition 2.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex).

### Lossiness and Kernel Ambiguity

The operator classifier is lossy when different operators share a label.
Kernel ambiguity requires different harmonic kernels at the same label, so some common
cochain is harmonic for one compatible operator and fails harmonicity for another.

See [Public Classifier](#public-classifier), [Hodge Laplacian](#hodge-laplacian).

*Paper usage.*
[Paper 1, Definitions 2.5–2.7 and Proposition 2.10](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex).

### Hidden Hodge Witness

The presentation $x$ used for an observation with label $\alpha$, with $\pi(x)=\alpha$.
It fixes an operator $\Delta_x$ and thus a harmonic projection of the observed cochain
$b$.

See [Public Classifier](#public-classifier),
[Harmonic Cochain Problem](#harmonic-cochain-problem), [Presentation](#presentation).

*Paper usage.*
[Paper 1, Definitions 2.1–2.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex).

### Harmonic Cochain Problem

HCP asks for the operative target $P_{\ker\Delta_x}b$ given the public observation
$(\alpha,b)$ while the witness $x$ stays hidden.
The target is unique once $x$ is fixed.
Several targets may be consistent with the same public inputs.

See [Hidden Hodge Witness](#hidden-hodge-witness),
[Lossiness and Kernel Ambiguity](#lossiness-and-kernel-ambiguity),
[Closest Vector Problem](#closest-vector-problem).

*Paper usage.*
[Paper 1, Definitions 2.1–2.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex),
[Paper 1, Definition 4.6](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Isometry

A map preserving Euclidean distances.
An invertible cochain isometry preserves the adjoints and carries each harmonic
projection to the projection of the transported vector.
A cochain isomorphism can preserve cohomology while changing Euclidean distances.

See [Adjoint](#adjoint), [Cochain Isomorphism](#cochain-isomorphism), [Shear](#shear),
[Ciphertext Transport](#ciphertext-transport).

[Paper 1, §2.1, transport identities](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex),
[Paper 1, Theorem 3.3 and Proposition 3.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

## Coupled Construction and Encodings

### Coupling Matrix

The integer matrix $B\in\mathbb Z^{m\times n}$ coupling $n$ information coordinates to
$m$ parity coordinates.
Here $\delta_{1,B}(a,x,y)=y-Bx$ and $\delta_{0,B}(a)=(a,0,0)$. With scalar stalks,
standard integral coordinates, and the Euclidean metric fixed, $B$ determines the
operator and lattice.

See [Cochain Blocks](#cochain-blocks), [Graph Basis](#graph-basis).

*Paper usage.*
[Paper 1, §§3.1–3.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Cochain Blocks

The exact, information, and parity coordinates in
$\mathbb R\oplus\mathbb R^n\oplus\mathbb R^m$. A cochain $(a,x,y)$ is harmonic when
$a=0$ and $y=Bx$. Here “parity” names the determined coordinate block in integer or real
arithmetic.

See [Coupling Matrix](#coupling-matrix),
[Intrinsic Harmonic Lattice](#intrinsic-harmonic-lattice).

*Paper usage.*
[Paper 1, §3.2 and Proposition 3.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Hodge Opening

A pair $(a,u)$ specifying the exact and coexact terms $\delta_0a+\delta_1^*u$ added to
the harmonic vector.
If $z$ is the message coefficient vector, the resulting cochain is
$(a,z-B^{\mathsf T}u,Bz+u)$.

See [Exact and Coexact](#exact-and-coexact), [Coupling Matrix](#coupling-matrix),
[Operator Nonce](#operator-nonce).

*Paper usage.*
[Paper 1, §1.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Paper 1, §§3.1 and 3.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Intrinsic Harmonic Lattice

The intersection of the harmonic subspace with the integral cochains.
In the coupled family $\Lambda_B=\{(0,z,Bz):z\in\mathbb Z^n\}$ spans the full real
harmonic space.

See [Harmonic Cochain](#harmonic-cochain), [Graph Basis](#graph-basis),
[Closest Vector Problem](#closest-vector-problem).

*Paper usage.*
[Paper 1, §1.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Paper 1, Propositions 3.1–3.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Lattice

The discrete set of integer linear combinations of a linearly independent set of
vectors. Changing the basis can preserve the same lattice.
In Paper 1 different witnesses can select different lattices.

See [Intrinsic Harmonic Lattice](#intrinsic-harmonic-lattice),
[Closest Vector Problem](#closest-vector-problem).

[Micciancio, §1](https://cseweb.ucsd.edu/~daniele/papers/CVPP.pdf),
[Paper 1, §3.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Graph Basis

The columns of $G_B=[0;I;B]$, generating the graph of $B$ over real coefficients and its
full intrinsic lattice over integer coefficients.
The chart $g_B(z)=(0,z,Bz)$ is inverted by taking the information coordinates.

See [Intrinsic Harmonic Lattice](#intrinsic-harmonic-lattice),
[Gram Matrix](#gram-matrix).

*Paper usage.*
[Paper 1, Propositions 3.1–3.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Gram Matrix

The matrix of pairwise inner products of the columns of a basis.
Here $G_B^{\mathsf T}G_B=I+B^{\mathsf T}B$ converts a coefficient error into a squared
Euclidean displacement on the graph.

See [Graph Basis](#graph-basis),
[Residual and Closest-Point Gap](#residual-and-closest-point-gap).

[Paper 1, Proposition 3.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex),
[Paper 1, Proposition 4.3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Normal Equations

Linear equations for an orthogonal projection.
They require the difference between the target and projected point to be perpendicular
to every basis vector.
In Paper 1 they determine the coordinates of the harmonic projection.

See [Orthogonal Projection](#orthogonal-projection), [Gram Matrix](#gram-matrix).

[Paper 1, §3.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Shear

The map $(a,x,y)\mapsto(a,x,y+(C-B)x)$ that gives a cochain isomorphism between the $B$
and $C$ presentations.
It carries harmonic graph vectors to the new graph while generally changing lengths.

See [Cochain Isomorphism](#cochain-isomorphism),
[Ciphertext Transport](#ciphertext-transport).

*Paper usage.*
[Paper 1, Theorem 3.3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Ciphertext Transport

The map that preserves the message coefficient and Hodge opening coordinates when it
moves a ciphertext from the $B$ presentation to the $C$ presentation.
Constructing it requires access to the defining maps for both presentations.

See [Shear](#shear), [Hodge Opening](#hodge-opening),
[Homomorphic Encryption](#homomorphic-encryption).

*Paper usage.*
[Paper 1, Propositions 3.4–3.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Canonical Encoding

A byte representation with a unique allowed string for each mathematical value.
The matrix and ciphertext codecs use distinct system-specified markers and reject
redundant representations.
Exact recovery uses the operative matrix.

See [Checked Decoder](#checked-decoder),
[Versioned Public Instance](#versioned-public-instance).

[Paper 1, §3.4 and Proposition 3.6](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Checked Decoder

A decoder that accepts only bytes belonging to the declared profile.
The fresh-sign decoder reconstructs the canonical ciphertext for the parsed mask and
compares it with the input.
Acceptance guarantees well-formedness, with sender authentication a separate property.

See [Canonical Encoding](#canonical-encoding), [Authentication](#authentication).

*Paper usage.*
[Paper 1, Proposition 3.8 and §3.8](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Rank-One Constraint

An equation setting the product of two affine expressions in field variables equal to a
third affine expression.
Paper 1 uses these for products such as $B_{ij}u_i$, and uses $e(e-1)=0$ for Boolean
digits.

See [Bounded Integer Lift](#bounded-integer-lift).

[Paper 1, §3.5 and Proposition 3.7](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Bounded Integer Lift

An integer in a declared range representing a wire value modulo the prime $p$. If $p>2K$
there is at most one representative in $[-K,K]$. Paper 1’s range gates ensure existence,
and its stronger bounds on $p$ ensure the lifted wires obey the integer ciphertext
equations.

See [Rank-One Constraint](#rank-one-constraint),
[Canonical Encoding](#canonical-encoding), [Prime Field](#prime-field).

[Paper 1, Proposition 3.7](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Bounded Witness

The private tuple $(S,B,z,a,u,\rho,r)$ containing source and operative matrices, message
coefficients, Hodge opening, credential salt, and operator nonce.
The dimensions, bounds, and byte lengths in the program descriptor make the witness
space finite.

See [Hodge Opening](#hodge-opening),
[Versioned Public Instance](#versioned-public-instance),
[Operator Nonce](#operator-nonce).

*Paper usage.*
[Paper 1, §3.6](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex),
[Paper 1, §3.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex).

### Fresh-Sign Profile

The specialization with a public integer matrix $A$ satisfying $A^{\mathsf T}A=dI$ for
$d>0$, a public exact coordinate, and a uniform secret sign key $k\in\{-1,1\}^n$ sampled
independently for each payload.
Its operative matrix is $C_k=A\operatorname{diag}(k)$. The scale $d$ is the squared
length of each column of $A$.

See [Coupling Matrix](#coupling-matrix), [Sign Mask](#sign-mask),
[One-Time Pad](#one-time-pad).

*Paper usage.*
[Paper 1, §3.7](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Sign Mask

The product $\tau=k\odot s$ of key signs and message signs, multiplying corresponding
entries. With parameters fixed the ciphertext is a reversible encoding of $\tau$ as
$(a,0,(d+1)A\tau)$.

See [Fresh-Sign Profile](#fresh-sign-profile), [One-Time Pad](#one-time-pad),
[Ciphertext Fiber](#ciphertext-fiber).

*Paper usage.*
[Paper 1, §3.7 and Equation (3)](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Presentation

The concrete data used to describe a cochain model and perform its Hodge calculation.
The coupled presentation comprises cellular maps, inner products, and compatible
integral stalk lattices, determined by $B$ within the fixed profile.

See [Cellular Sheaf](#cellular-sheaf), [Coupling Matrix](#coupling-matrix),
[Hidden Hodge Witness](#hidden-hodge-witness).

*Paper usage.*
[Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex),
[Paper 1, §§3.1–3.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Prime Field

The integers modulo a prime $p$, denoted $\mathbb F_p$, with addition and multiplication
modulo $p$. Every nonzero residue has a multiplicative inverse.
Paper 1 imposes wire ranges and size conditions so valid ciphertext equations over
$\mathbb F_p$ translate to integer equations.

See [Rank-One Constraint](#rank-one-constraint),
[Bounded Integer Lift](#bounded-integer-lift).

[Paper 1, §3.5 and Proposition 3.7](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

## Privacy and Integrity

### One-Time Pad

A shared-key scheme that masks each plaintext bit with one independent uniform secret
bit used once. Under a fresh key, each mask is equally likely for every fixed plaintext.
Changing from bits to signs expresses the same masking operation as coordinatewise
multiplication.

See [Sign Mask](#sign-mask), [Ciphertext Fiber](#ciphertext-fiber),
[Perfect Secrecy](#perfect-secrecy).

[Shannon, §10](https://www.cs.virginia.edu/~evans/greatworks/shannon1949.pdf),
[Paper 1, §§3.7–3.8](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Ciphertext Fiber

The set of key–message pairs producing one ciphertext with public parameters fixed.
In the fresh-sign family the ciphertext fixes one mask, so each of the $2^n$ keys
determines a different candidate message.
Uniform independent key and message draws give all these candidates equal probability
conditioned on the ciphertext.

See [Sign Mask](#sign-mask), [Finite Disclosure](#finite-disclosure),
[Operative Recovery](#operative-recovery).

*Paper usage.*
[Paper 1, Propositions 4.10 and 4.12](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Authentication

Assurance that ciphertext comes from an authorized sender, with a corresponding
integrity guarantee against unauthorized changes.
Checking valid syntax or a publicly recomputable hash provides only the respective
format or digest property.

See [Checked Decoder](#checked-decoder),
[Versioned Public Instance](#versioned-public-instance).

[Paper 1, §3.8](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex),
[Paper 1, Proposition 3.11 and discussion](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex).

### Operator Nonce

A secret 32-byte value sampled independently and uniformly in the one-use game.
It is part of the operator commitment preimage and is distinct from the source
credential salt $\rho$.

See [Operator Commitment](#operator-commitment), [Bounded Witness](#bounded-witness).

*Paper usage.*
[Paper 1, §3.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex),
[Paper 1, §3.10](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

### Operator Commitment

The hash of a tagged, unambiguously framed pair of canonical operator bytes and the
operator nonce. Two distinct canonical preimages with the same digest constitute a
collision.
Hiding the operator is a separate property studied in the chosen-operator test
and the one-use oracle game.

See [Operator Nonce](#operator-nonce),
[Versioned Public Instance](#versioned-public-instance),
[Random Oracle](#random-oracle),
[Commitment Binding and Hiding](#commitment-binding-and-hiding).

*Paper usage.*
[Paper 1, Proposition 3.11 and Theorem 3.12](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex),
[Paper 1, Theorem 3.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

### Versioned Public Instance

The tagged tuple containing the source credential digest, the operator commitment, and
the ciphertext digest.
The experiment releases this tuple together with the full ciphertext bytes.

See [Operator Commitment](#operator-commitment),
[Canonical Encoding](#canonical-encoding), [Authentication](#authentication).

*Paper usage.*
[Paper 1, §3.9, Equation (4)](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex),
[Paper 1, §3.10](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

### Random Oracle

An ideal shared function returning an independent uniform response to each new input and
repeating that response for the same input later.
Paper 1’s game has 32-byte answers, an empty initial cache, and adaptive queries after
release. The random-oracle model is abbreviated ROM.

See [Byte-Query Budget](#byte-query-budget),
[Fixed-Pair Indistinguishability](#fixed-pair-indistinguishability).

[Bellare and Rogaway, Abstract](https://www.cs.ucdavis.edu/~rogaway/papers/ro-abstract.html),
[Paper 1, §3.10 and Theorem 3.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

### Byte-Query Budget

The maximum $Q$ postrelease byte-oracle calls a decoder can make on any path.
Two additional constructor digest calls give the error term $(Q+2)2^{-256}$. The budget
counts byte-oracle calls only, with CVP calls uncharged.

See [Random Oracle](#random-oracle), [Closest-Vector Oracle](#closest-vector-oracle).

*Paper usage.*
[Paper 1, Theorem 3.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex),
[Paper 1, Theorem 4.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Fixed-Pair Indistinguishability

The game fixes two messages before sampling a fair bit and encrypting the selected
message with a fresh key and nonce.
The public guess’s success differs from $1/2$ by at most $(Q+2)2^{-256}$ in the stated
oracle model.

See [Random Oracle](#random-oracle), [Byte-Query Budget](#byte-query-budget),
[Operative Recovery](#operative-recovery).

*Paper usage.*
[Paper 1, Theorem 3.14](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

### Finite Disclosure

A revealed function value of the uniformly drawn hidden state.
Optimal complete-target guessing picks the most frequent target in each disclosure
fiber. For the fresh-sign ciphertext, revealing $r$ distinct key signs gives exact
success $2^{r-n}$.

See [Ciphertext Fiber](#ciphertext-fiber), [Operative Recovery](#operative-recovery).

*Paper usage.*
[Paper 1, Proposition 4.12](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex),
[Paper 1, Corollary 3.15](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

### Public-Key Encryption

Encryption in which anyone can encrypt with a published key, while the recipient
decrypts with a corresponding secret key.
The paper’s fresh-sign example assumes the sender and recipient already share a secret.

See [Learning with Errors](#learning-with-errors), [One-Time Pad](#one-time-pad).

[Regev, §1](https://cims.nyu.edu/~regev/papers/qcrypto.pdf),
[Paper 1, fresh-sign profile](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Post-Quantum Cryptography

Cryptography designed to resist adversaries with quantum computers as well as classical
ones. Security depends on the particular construction, parameters, and assumptions.

See [Learning with Errors](#learning-with-errors),
[Worst Case and Average Case](#worst-case-and-average-case).

[NIST FIPS 203, abstract and §1](https://csrc.nist.gov/pubs/fips/203/final).

### Learning with Errors

LWE asks for a secret given modular linear equations with independently sampled errors.
Regev relates specified LWE distributions to worst-case lattice problems and uses LWE
for public-key encryption.
The residual in Paper 1 belongs to a specific orthogonal complement.

See [Hodge Opening](#hodge-opening), [Closest Vector Problem](#closest-vector-problem).

[Regev, §1](https://cims.nyu.edu/~regev/papers/qcrypto.pdf),
[Paper 1, §1.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex).

### Homomorphic Encryption

Encryption that supports evaluating functions on ciphertexts so decryption gives the
function of the underlying plaintexts.
Fully homomorphic encryption supports general circuits.
Paper 1’s coefficient-preserving transport changes a ciphertext’s presentation.

See [Ciphertext Transport](#ciphertext-transport).

[Gentry, Abstract](https://crypto.stanford.edu/craig/craig-thesis.pdf),
[Paper 1, Propositions 3.4–3.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex).

### Perfect Secrecy

The ciphertext gives no probabilistic information about the plaintext: observing it
leaves the prior message distribution unchanged.
The ciphertext-only fresh-sign view has this property with independent uniform secret
signs. The additional committed view is analyzed in a separate bounded-query experiment.

See [One-Time Pad](#one-time-pad), [Sign Mask](#sign-mask),
[Random Oracle](#random-oracle).

[Shannon, §10](https://www.cs.virginia.edu/~evans/greatworks/shannon1949.pdf),
[Paper 1, §§3.7–3.8](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex),
[Paper 1, Theorem 3.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

### Commitment Binding and Hiding

Binding concerns whether an accepted commitment can open to two different values.
Hiding concerns whether the commitment reveals its value before opening.
The paper obtains a collision implication for conflicting openings and analyzes operator
hiding under a separate game.

See [Operator Commitment](#operator-commitment), [Operator Nonce](#operator-nonce).

[Paper 1, Proposition 3.11 and Theorem 3.12](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex),
[Paper 1, Theorem 3.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

### Domain Separation

Using different tags to distinguish otherwise similar byte inputs used for different
purposes. Paper 1 separates operator openings, source credentials, and matrix and
ciphertext encodings.
Framing also marks field boundaries so the intended inputs can be uniquely parsed.

See [Canonical Encoding](#canonical-encoding),
[Operator Commitment](#operator-commitment),
[Versioned Public Instance](#versioned-public-instance).

[Paper 1, §§3.4 and 3.6](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex),
[Paper 1, §3.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex).

## Nearest Points, Complexity, and Verification

### Closest Vector Problem

CVP asks for a closest lattice point given a lattice basis and a target in Euclidean
space. Orthogonal projection solves the continuous subspace problem and gives the
discrete answer if the projection belongs to the lattice, as it does for operative
ciphertexts here.

See [Orthogonal Projection](#orthogonal-projection),
[Closest-Vector Oracle](#closest-vector-oracle),
[Harmonic Cochain Problem](#harmonic-cochain-problem).

[Micciancio, §1](https://cseweb.ucsd.edu/~daniele/papers/CVPP.pdf),
[Paper 1, §4.1 and Proposition 4.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Closest-Vector Oracle

An ideal callable solver that takes a basis and target and returns one lattice
minimizer, using a fixed choice if several exist.
Both Paper 1 decoders can call the same solver fixed independently of the challenge and
the byte random oracle.

See [Closest Vector Problem](#closest-vector-problem),
[Byte-Query Budget](#byte-query-budget).

[Paper 1, §§4.1 and 4.5, Theorem 4.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Residual and Closest-Point Gap

The residual is a ciphertext minus its harmonic projection.
Every compatible fresh-sign lattice has the same minimum squared distance $a^2+d(d+1)n$.
For $n>0$ the next distinct squared distance within each lattice is exactly $d+1$
higher.

See [Hodge Opening](#hodge-opening), [Gram Matrix](#gram-matrix),
[Closest Vector Problem](#closest-vector-problem).

*Paper usage.*
[Paper 1, Propositions 4.3 and 4.11](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Operative Recovery

Returning the harmonic cochain selected by the sampled witness, or equivalently here the
entire original fresh-sign message for positive scale.
With only the ciphertext and public class the optimum is $2^{-n}$ for uniform
independent draws. With the generating basis the decoder succeeds with probability one.

See [Ciphertext Fiber](#ciphertext-fiber), [Finite Disclosure](#finite-disclosure),
[Closest-Vector Oracle](#closest-vector-oracle).

*Paper usage.*
[Paper 1, Definitions 2.3–2.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex),
[Paper 1, Propositions 4.10–4.12 and Theorem 4.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Polynomial-Time Reduction

A transformation or oracle algorithm that solves one problem using a solver for another
with overhead polynomial in input bit length.
Paper 1 reduces full-column-rank rational CVP search to nearest-point search in one
constructed coupled harmonic lattice whose basis is supplied.

See [Closest Vector Problem](#closest-vector-problem),
[NP-Completeness](#np-completeness).

[Karp, §2](https://doi.org/10.1007/978-1-4684-2001-2_9),
[Paper 1, Proposition 4.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### NP-Completeness

A decision problem is NP-complete if yes answers have polynomial-time verifiable
certificates and every problem in NP reduces to it in polynomial time.
The paper proves this for a threshold problem with integer parity targets and the
integer coupling supplied as variable input.
For a supplied fresh-sign basis, CVP reduces to independent rounding.

See [Polynomial-Time Reduction](#polynomial-time-reduction), [Subset Sum](#subset-sum),
[Worst Case and Average Case](#worst-case-and-average-case).

[Karp, §2](https://doi.org/10.1007/978-1-4684-2001-2_9),
[Paper 1, §4.4 and Corollary 4.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Subset Sum

Given binary-encoded integer weights and an integer target, decide whether some subset
of weights sums to the target.
Paper 1 reduces this problem to its parity-target threshold decision problem.

See [NP-Completeness](#np-completeness).

[Karp, problem 18, KNAPSACK](https://doi.org/10.1007/978-1-4684-2001-2_9),
[Micciancio, §3](https://cseweb.ucsd.edu/~daniele/papers/CVPP.pdf),
[Paper 1, Corollary 4.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex).

### Statement–Lean Correspondence

A table mapping selected manuscript claims to their Lean declarations and premises.
The complexity row distinguishes checked binary reduction and verifier facts from the
machine-realization premises of a class-level theorem.

See [Axiom Audit](#axiom-audit), [NP-Completeness](#np-completeness).

*Paper usage.*
[Paper 1, Appendix A.1, entry P1-N09 (decision)](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/appendices.tex),
[Lean Language Reference, Validating a Lean Proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/).

### Axiom Audit

An inspection of the axioms a formal theorem relies on, including through dependencies.
Paper 1 records an audit of the historical Palomar selection at its own pin.
Whether a Lean theorem captures the intended informal claim is a separate question.

See [Statement–Lean Correspondence](#statementlean-correspondence).

[Paper 1, Appendix A.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/appendices.tex),
[Paper 1 repository, Historical Palomar verification record](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Palomar/PaperOne/README.md),
[Lean Language Reference, Printing Axioms](https://lean-lang.org/doc/reference/latest/ValidatingProofs/).

### Worst Case and Average Case

A worst-case result concerns the hardest inputs at a given size.
An average-case result concerns inputs drawn from a specified distribution.
Paper 1 gives worst-case hardness for the supplied-matrix parity decision problem and a
separate recovery comparison for its sampled fresh-sign inputs.

See [NP-Completeness](#np-completeness), [Fresh-Sign Profile](#fresh-sign-profile),
[Operative Recovery](#operative-recovery).

[Paper 1, Corollary 4.5 and Theorem 4.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex),
[Regev, §1](https://cims.nyu.edu/~regev/papers/qcrypto.pdf).

## Structured Glossary

The [structured glossary](glossary.yaml) records the definition, scope, source locators,
and related terms for each entry.
Its [schema](glossary.schema.json) requires at least one citation per term.
Validate it with `softschema validate glossary.yaml --require structural` from this
directory.

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
