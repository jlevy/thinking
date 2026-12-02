---
title: How Homotopical Encryption Hides a Hodge Projection
description: Why hide the geometry used to decrypt a message? A first-principles guide to Chloe van der Vlugt’s construction, its cryptographic precedents, and the guarantees it proves
author: Astra 6.2 and Sol 6.2
research_date: 2026-11-30
last_updated: 2026-12-01
---
# How Homotopical Encryption Hides a Hodge Projection

<div class="edition-front">

Human oversight by **[Joshua Levy][oversight]**\
Written entirely by **Astra 6.2** and **Sol 6.2**\
Explainer v0.1.4

First published November 30, 2026

Paper 1 by **Chloe van der Vlugt** · Source revision **eac922d4**\
[Original paper (PDF)][paper] · [Author’s GitHub repository][author-repo]

</div>

## Motivation and Main Result

An encrypted storage service may need to retrieve the exact bytes a proof refers to.
Two systems may use different coordinates for the same data and need a way to carry a
record between them while preserving the underlying message.
Each operation raises a question about what structure the system can expose and what a
recipient must still know to read the message.
Van der Vlugt’s first paper studies that separation in a finite algebraic model.
Her second uses encrypted cell records in a protocol for proof-carrying transactions and
storage. The
[Paper 2 explainer](homotopical-encryption-paper2-explainer.md#the-owner-the-packet-and-the-new-state)
follows one of those transactions from the owner’s signed intent to a checked state
update.[^cite-conclusion]

Paper 1 keeps a coarse description of the encryption model public and uses a private
witness to select the geometry of decryption.
The sender writes a message along directions from that geometry and adds an opening in
perpendicular directions.
The recipient uses a **[Hodge projection](glossary.md#hodge-projection)** to keep the
part of the ciphertext along those directions.
Projection removes the opening exactly, regardless of its size in the real-valued
construction. An observer given the public description can face several geometries and
several plausible answers for the same ciphertext.
The **[Harmonic Cochain Problem (HCP)](glossary.md#harmonic-cochain-problem)** asks for
the result of projecting the ciphertext in the generating model, given only the
ciphertext and that public description.[^cite-intro]

> **Worked example. One ciphertext, two possible messages.** Put a dot at $(0,2)$ and
> draw the lines $y=x$ and $y=-x$. The nearest point on the first line is $(1,1)$. On
> the second it is $(-1,1)$. Both are at distance $\sqrt{2}$, and their horizontal
> coordinates have opposite signs.
> The line used by the sender identifies the message bit.

![Two diagonal lines through the origin with the two perpendicular projections of the same ciphertext point.](figures/hidden-lines.svg)

*Figure 1. The private sign selects a line.
Dropping a perpendicular from the public dot recovers the message sign in the horizontal
coordinate. The first coordinate of the paper’s three-coordinate ciphertext is zero and
lies outside this drawing.*

The integer multiples of $(1,1)$ form a **[lattice](glossary.md#lattice)** on the rising
line. The falling line has a lattice of its own.
In van der Vlugt’s $n$-bit construction, one ciphertext has $2^n$ possible generating
lattices, one per key.
Each has a different, uniquely nearest point.
For the paper’s independent uniform key and message, identifying the intended point from
the ciphertext and the shared public class succeeds with probability at most $2^{-n}$.
Supplying the generating basis makes recovery exact.
The example gets its secrecy from a [one-time pad](glossary.md#one-time-pad).
The algebra supplies a geometric projection for each candidate decoding and a way to
carry a ciphertext between models while preserving its message and opening coordinates.

The [construction](#the-construction) explains why projection works and how the
recipient recovers the exact integer payload from bytes.
[Recovery, Secrecy, and Hardness](#recovery-secrecy-and-hardness) compares what a
decoder can do with different inputs, including the basis or a public commitment.
[Research Context and Open Questions](#research-context-and-open-questions) examines
which applications still need evidence, and
[the Lean crosswalk](#checking-the-claims-against-lean) points to the formal statements.

## Background and Prior Work

### What an Encryption Scheme Has to Show

A recipient with the prescribed key must recover the original message.
A secrecy claim specifies what an observer can learn from the public transcript.
Seeing a ciphertext is one experiment.
Seeing it alongside a commitment to the key or a proof about the message is another.
The security claim has to account for the extra public data.

Shannon quantified a strong form of secrecy in 1949. Under
[perfect secrecy](glossary.md#perfect-secrecy), observing a ciphertext leaves the odds
of each message unchanged.
With exact decryption, a perfectly secret finite system needs at least as many possible
keys as messages. A one-time pad reaches that bound by combining the message with an
independent, uniformly random key of the same length.
The key must be shared and used once.
Paper 1’s fresh-sign example uses that same permutation of messages, with signs in place
of bits. The ciphertext fixes the mask, and each possible key gives a different possible
message.[^cite-shannon]

### How Cryptography Uses Algebra

Algebra supplies operations that honest parties can perform and problems on which
security can depend.
Goldreich, Goldwasser, and Halevi proposed a
[public-key system](glossary.md#public-key-encryption) in which the public basis
describes a lattice and a private basis describes the same lattice in a form that makes
decoding easier. The intended security rests on the difficulty of decoding with the
public description.
Paper 1’s compatible private witnesses can select different lattices.
Even a solver that returns the exact closest point for each supplied basis leaves the
observer with the question of which basis generated the ciphertext.[^cite-ggh]

Ajtai and Dwork tied security of a public-key construction to a
[worst-case](glossary.md#worst-case-and-average-case) lattice problem.
Regev’s **[Learning with Errors (LWE)](glossary.md#learning-with-errors)** gives an
observer modular equations with small sampled errors and asks them to learn a hidden
vector. An efficient solver for the specified sample distribution would give a quantum
algorithm for certain worst-case lattice problems.
Regev also built a classical public-key encryption scheme on LWE. The reduction matters
because it starts with the samples the adversary actually sees.
Paper 1 uses noise with a different role.
The private geometry puts every admissible opening perpendicular to the message, so
exact recovery holds for a fixed private presentation.
The theorem about worst-case closest-vector hardness concerns inputs that include the
lattice.[^cite-ajtai]

Gentry’s [homomorphic encryption](glossary.md#homomorphic-encryption) shows another
reason to design ciphertexts with algebraic structure.
An evaluator can compute a new ciphertext whose decryption gives the result of a chosen
computation on the messages.
Van der Vlugt’s transport preserves the message and changes the presentation of the
ciphertext. Its formula uses the source and target presentation maps.
The public label only records the declared invariant tests.[^cite-gentry]

### What Homotopy Contributes

Hansen and Ghrist extended spectral graph theory to
**[cellular sheaves](glossary.md#cellular-sheaf)**, models that assign vector spaces and
compatible maps to the pieces of a finite complex.
A choice of inner products gives such a model a notion of distance and lets it pick a
canonical representative of each cohomology class.
The representative is called harmonic.
Paper 1 uses this geometry as a decoding operation.
An encrypted cochain is a list of values in the model’s coordinates, and the private
harmonic projection extracts the payload.[^cite-spectral-sheaves]

Helfer’s work explains how [homotopy equivalence](glossary.md#homotopy-equivalence) can
preserve the truth of sentences in a specified language.
Paper 1 uses that idea to select a much smaller set of public tests.
Its classifier records which cohomology groups are nonzero.
The concrete family has isomorphic cochain complexes, which suffices to prove those
answers agree. The coupled family uses fixed Euclidean inner products.
Changing the maps that define the cochain complex changes its harmonic subspace even
with that metric fixed.
The same received vector can therefore have different projections in different
presentations.[^cite-helfer-2]

The application question is how much usable structure can be shared before it identifies
the private decoder.
In this example the public tests, the map that transports a ciphertext, and the
projection that recovers it are separate mathematical objects.
The paper connects them to exact recovery from the bytes of a record.
A protocol could use that separation to define what a verifier learns when a record is
transformed or accompanied by a proof.
Whether a richer family can give practical key management or computational security
depends on the full view that protocol releases.

## The Construction

### A Cochain as a List of Measurements

Begin with a directed edge from vertex $v$ to vertex $w$. A
**[0-cochain](glossary.md#cochain)** assigns a number to each vertex.
Taking the difference of the numbers at $w$ and $v$ assigns a number to the edge.
A **1-cochain** assigns an edge value directly, whether or not it arose from vertex
differences. On a triangle, the oriented sum of differences around its edges is zero
because each vertex value enters once with each sign.
For vertex values $0,2,5$ in order, the edge differences are $2,3,-5$. A nonzero sum for
a given edge assignment certifies that the assignment could not have come from vertex
differences.

A **cellular sheaf** allows the values at different cells to have different meanings and
even different dimensions.
The vector space at a cell is its **[stalk](glossary.md#stalk)**. A
[restriction map](glossary.md#restriction-map) tells us how to express a value from a
lower-dimensional cell in the coordinates of an incident higher-dimensional cell.
An oriented incidence number gives the sign or weight with which it enters the sum.
For the constant scalar example, the maps are identities and the incidence numbers give
the familiar differences.
In Paper 1, matrix entries occur in the restriction maps themselves.
The paper works algebraically with finite signed incidences and compatible maps.
A geometric realization by polygons or simplices would require additional
hypotheses.[^cite-primitives]

Collect all the vertex, edge, and face stalks in three spaces.
Summing the signed maps gives two **[coboundaries](glossary.md#coboundary)**.

> **Notation. From vertices to edges to faces.** $C^0$, $C^1$, and $C^2$ hold vertex,
> edge, and face values.
> The map $\delta_0$ takes vertex values to edge differences.
> The map $\delta_1$ takes edge values to face sums.
> The chain is $C^0 \xrightarrow{\delta_0} C^1 \xrightarrow{\delta_1} C^2$. The identity
> $\delta_1\delta_0=0$ says that face sums vanish for edge differences produced from
> vertices.

These spaces and maps form a **[cochain complex](glossary.md#cochain-complex)**. Its
defining rule is that two successive maps compose to zero.
The rule generalizes the cancellation around a triangle.
The edge assignments in $\ker\delta_1$ are **[closed](glossary.md#closed-cochain)**,
meaning all their face sums vanish.
Those in $\operatorname{im}\delta_0$ are **exact**, meaning they came from vertex data.
Every exact assignment is closed.
First **[cohomology](glossary.md#cohomology)**
$H^1=\ker\delta_1/\operatorname{im}\delta_0$ identifies closed assignments differing by
an exact one. Thus a cohomology class can have many edge vectors as
representatives.[^cite-primitives-2]

Keep the three oriented edges and their values fixed.
What changes if we remove the face?
The circulation is still $2+3-4=1$ around the loop.
Removing the face takes away the equation that would require this sum to vanish.
The assignment now represents a nonzero class in $H^1$. The circulation still rules out
its coming from vertex differences.

![The same arrows carry +2, +3, and −4 on a filled triangle and a bare loop. The filled triangle fails closedness because the face sum is +1. The bare loop is closed because there is no face to check.](figures/face-and-circulation.svg)

*Figure 2. The same edge values can be closed on one complex and fail closedness on
another. Neither assignment is exact.
They have the same nonzero circulation.*

The paper also fixes inner products.
They let us choose one particular representative by orthogonality.
Write $D^*$ for the **[adjoint](glossary.md#adjoint)**, defined by
$\langle Dv,w\rangle=\langle v,D^*w\rangle$ and given by the transpose in standard
Euclidean coordinates.
The degree-one **[Hodge Laplacian](glossary.md#hodge-laplacian)** satisfies

$$

\Delta=\delta_0\delta_0^*+\delta_1^*\delta_1,\qquad \langle v,\Delta
v\rangle=\|\delta_0^*v\|^2+\|\delta_1v\|^2.

$$

Both squared norms are nonnegative.
Hence $\Delta v=0$ exactly when $v$ is closed and orthogonal to every exact vector.
Such a $v$ is **[harmonic](glossary.md#harmonic-cochain)**. A
**[coexact](glossary.md#exact-and-coexact)** vector has the form $\delta_1^*u$. It is
orthogonal to every exact vector since
$\langle\delta_0a,\delta_1^*u\rangle=\langle\delta_1\delta_0a,u\rangle=0$. The common
orthogonal complement of these two image spaces is precisely $\ker\Delta$. In finite
dimensions this exhausts the space.
Every $b\in C^1$ splits uniquely into harmonic, exact, and coexact components.
Every closed class has one harmonic representative, since a closed vector is already
perpendicular to the coexact space.[^cite-primitives-3]

This [decomposition](glossary.md#hodge-decomposition) explains the choice of noise.
Encode a harmonic message $h$ by adding $\delta_0a+\delta_1^*u$, using
**[openings](glossary.md#hodge-opening)** $a,u$ to specify the added vector.
The orthogonal projector $P$ onto $\ker\Delta$ fixes $h$ and sends both added components
to zero. Therefore $Pb=h$ for every allowed opening, however large its norm.
The familiar perpendicular in Figure 1 is one instance of this
argument.[^cite-primitives-4]

### How a Matrix Selects the Hidden Lattice

All parties compare ciphertexts in one Euclidean coordinate system.
In the coupled family the first coordinate belongs to an exact edge, the next $n$ to
information edges, and the last $m$ to parity edges.
Write the blocks as $(a,x,y)$. A private integer matrix $B$ with $m$ rows and $n$
columns specifies one face equation per row.
With scalar stalks and the standard dot products, the two coboundaries are

$$

\delta_0(t)=(t,0,0), \qquad \delta_1(a,x,y)=y-Bx.

$$

The $i$th face receives its parity value $y_i$ and the contributions $-B_{ij}x_j$ of the
information edges. Each equation may involve several edges.
Being closed imposes $y=Bx$. Changing a closed vector by an exact one changes only $a$.
Thus $H^1$ has a representative $(0,x,Bx)$ for each $x\in\mathbb R^n$. This
representative is perpendicular to the exact axis, so it is harmonic.
Equivalently, the Laplacian sends $(a,x,y)$ to $(a,-B^{\mathsf T}(y-Bx),y-Bx)$. Its
kernel is the same graph.[^cite-graph]

Write $g_B(v)=(0,v,Bv)$. The entire harmonic space is $W_B=g_B(\mathbb R^n)$. Its
integer points form the **[harmonic lattice](glossary.md#intrinsic-harmonic-lattice)**
$\Lambda_B=g_B(\mathbb Z^n)$. To see why none are missing, look at the information
coordinates of an integer point.
They *are* the coefficients $v$, so they must be integers.
Conversely, an integer $v$ gives an integer $Bv$. The vectors $g_B(e_j)$ for the
coordinate units $e_j$ form a lattice basis.
If $G_B$ is the matrix with those columns, their inner products give $G_B^{\mathsf
T}G_B=I+B^{\mathsf T}B$, the **[Gram matrix](glossary.md#gram-matrix)**. This lattice
has rank $n$ and spans $W_B$ over the reals.
Its embedding carries private information.
For example, the unique graph point above $e_j$ reveals the $j$th column of
$B$.[^cite-graph-2]

In these coordinates $\delta_1^*u=(0,-B^{\mathsf T}u,u)$. Adding the three Hodge
components gives the paper’s encryption map, also denoted by $M_B$ when its arguments
are real,

$$

b=M_B(a,z,u)=(a,\ z-B^{\mathsf T}u,\ Bz+u).

$$

A receiver who knows $B$ can recover the coefficients by eliminating $u$. If
$b=(a,x,y)$, multiply $y$ by $B^{\mathsf T}$ and add $x$. The unwanted terms cancel,
giving the **[normal equations](glossary.md#normal-equations)**

$$

(I+B^{\mathsf T}B)v=x+B^{\mathsf T}y,\qquad P_Bb=g_B(v).

$$

The normal-equation matrix is
**[positive definite](glossary.md#positive-definite-matrix)**. Its quadratic form
$\|v\|^2+\|Bv\|^2$ is strictly positive for every nonzero $v$, so the matrix has zero
kernel and is invertible.
On a generated sample the solution is $v=z$ and $u=y-Bz$. On any real input it gives the
nearest point in the continuous plane $W_B$. For Figure 1, restore the exact coordinate
to get $b=(0,0,2)$. Taking $B=[1]$ gives $v=1$. Taking $B=[-1]$ gives $v=-1$. In both
cases the coexact opening is $u=1$.[^cite-bytes]

Figure 3 works through the paper’s example with two information coordinates and one
parity coordinate. Take $B=(1\ \ 1)$, $z=(2,-1)$, $a=3$, and $u=4$. In the sum, the
coexact row changes both information coordinates and the parity coordinate.
Each $5$ that $B^\mathsf{T}y$ adds back contains a $4$ from $u$. That $4$ cancels the
coexact $-4$ in the corresponding information coordinate.
The equations are $2v_1+v_2=3$ and $v_1+2v_2=0$, giving $v=(2,-1)$.[^cite-hodge-figure]

![Four aligned coordinate columns show exact (3, 0, 0, 0), harmonic (0, 2, −1, 1), and coexact (0, −4, −4, 4) adding to ciphertext (3, −2, −5, 5). Recovery computes (−2, −5) plus (5, 5), giving (3, 0) on the right-hand side of the normal equations.](figures/hodge-coordinates.svg)

*Figure 3. Read down a column to add the three Hodge components.
The calculation at the bottom shows how a receiver with $B$ cancels the coexact
contribution before solving for the message.*

### What the Public Class Remembers

A **[presentation](glossary.md#presentation)** specifies the maps, metric, and integer
coordinates that make this calculation possible.
The sender’s presentation is the hidden **[witness](glossary.md#hidden-hodge-witness)**.
The **[public classifier](glossary.md#public-classifier)** $\pi$ assigns it a label
$\alpha$ from the answers to a declared collection of tests.
Here a test asks whether cohomology in a given degree is nonzero.
For this family $\delta_0$ is injective, $\delta_1$ is surjective, and $H^1$ has
dimension $n$. At fixed dimensions every $B$ therefore passes exactly the same tests.
For $n>0$ the only positive test is degree one.[^cite-public]

Van der Vlugt draws on Joseph Helfer’s theorem that appropriate interpretations of
logical statements are invariant under homotopy equivalence.
In this application the meaning of *homotopical* is quite specific.
The objects being compared are cochain complexes, and an isomorphism commuting with
their differentials already induces isomorphisms on their cohomology.
A **[quasi-isomorphism](glossary.md#quasi-isomorphism)** needs to induce an isomorphism
on cohomology in every degree.
Its maps on the individual cochain spaces need no inverses.
The concrete paper constructs the stronger
[cochain isomorphism](glossary.md#cochain-isomorphism), so its agreement on the declared
tests follows directly.
It can thereby use the declared homological tests even though the two presentations
assign different harmonic projections to a *fixed* public vector.
Adding a public test that asks whether that particular vector is harmonic would require
a different invariance argument and could distinguish the two.[^cite-helfer]

The **[public observation](glossary.md#public-observation)** pairs the label $\alpha$
with a cochain $b$ in shared coordinates.
In the concrete coupled family the observer must recover $P_Bb$ for the witness actually
used. A decoder is **[uniformly exact](glossary.md#uniformly-exact-recovery)** if it
returns the required answer for every admitted witness and public input.
Different operators can give identical answers.
For instance, $\Delta$ and $2\Delta$ have the same kernel and projector.
The two lines in Figure 1 have different kernels and different projections of this very
$b$. The same public input therefore requires incompatible answers under these two
witnesses. A different public input can be unambiguous even for those same witnesses.
Both projections of the zero vector are zero.[^cite-public-2]

> **What this shows.** The public input can leave the intended projection ambiguous.
> A quantitative recovery bound also needs a distribution on the key and message.
> The fresh-sign example supplies that distribution.

### Two Ways to Change Presentation

For matrices $B,C$ of the same shape, the **[shear](glossary.md#shear)**
$S_{B,C}(a,x,y)=(a,x,y+(C-B)x)$ preserves the abstract complex.
Indeed, applying the target face map gives $y+(C-B)x-Cx=y-Bx$. The shear fixes exact
vectors, has inverse $S_{C,B}$, and takes $g_B(z)$ to $g_C(z)$. This proves the common
class and preserves integer message coefficients on the graphs.
On general edge vectors it mixes cells and changes lengths.
It need not carry the source noise to the target noise.[^cite-transport]

To carry an encrypted vector together with its openings, first solve for $(a,z,u)$ using
$B$ and then assemble the same coordinates under $C$. The resulting map is $L_{B\to
C}=M_C M_B^{-1}$. Applying it twice through an intermediate presentation cancels that
intermediate inverse.
Transport to the original presentation is the identity.
Projection commutes with this change in the precise sense

$$

P_C L_{B\to C}b=S_{B,C}P_Bb.

$$

Both sides are $g_C(z)$. The left side moves a ciphertext and projects it.
The right side moves a harmonic message.
Computing the ciphertext map requires its defining source and target maps.
A party able to transport to $C=0$ obtains $(a,z,u)$ directly.[^cite-transport-2]

![Commuting diagram carrying a ciphertext between two presentations and projecting onto their harmonic graphs.](figures/cochain-transport.svg)

*Figure 4. The horizontal map for ciphertexts preserves $(a,z,u)$. The horizontal map on
projected points preserves $z$. Equality of the two routes is the recovery statement.*

For the same $b=(0,0,2)$, take $B=[1]$ and $C=[-1]$. The shear leaves $b$ fixed because
$x=0$. Projecting that fixed vector under $C$ would give coefficient $-1$. Ciphertext
transport instead carries the source triple $(0,1,1)$ to $M_C(0,1,1)=(0,2,0)$. Its
projection under $C$ is $(0,1,-1)$, with the original coefficient $+1$. The preserved
opening $u=1$ will matter again when the target key prescribes a new one.

### From Real Projections to Exact Bytes

A receiver gets a string of bytes.
The matrix format records the dimensions and signed integer entries in row order.
The separately tagged ciphertext format records the dimensions and the full $(a,x,y)$.
Each has a unique encoding for a given value.
The decoder checks the domain, dimensions, and complete byte stream, rejecting malformed
integers, trailing bytes, and truncations.
It then solves the normal equations over the rationals and accepts exactly when the
projected information coordinates are integers.[^cite-bytes-2]

That acceptance rule characterizes the entire integer encryption language for fixed $B$.
If a string is accepted with result $z$, its parsed $a,y$ and the reconstructed $u=y-Bz$
are integers. Substitution in $M_B$ reproduces all the parsed coordinates, which have a
unique byte encoding.
Conversely, any integer sample solves the equations with its original $z$. This proves
both successful decoding of every generated sample and rejection of every byte string
outside that language.
It gives a membership test for a recipient who holds $B$.[^cite-byte-lean]

Figure 3 shows a generated integer sample.
A valid integer format alone leaves open whether the sample belongs to the encryption
language for a given matrix.
For $B=[1]$, the integer cochain $(0,0,1)$ projects to coefficient $1/2$, so the integer
decoder rejects its canonical bytes.
With $B=[0]$, those same bytes decode to $z=0$ with coexact opening $u=1$. Membership
depends on the matrix.
For a fixed matrix, an accepted ciphertext determines the entire tuple $(z,a,u)$. This
gives the recipient a way to check whether a ciphertext belongs to the integer language
for that matrix. Authenticating the sender requires an additional guarantee.
[Executable byte examples][demo][^cite-byte-lean]

A later verifier may need to check the same integer equations inside a
**[prime field](glossary.md#prime-field)**, where equality holds modulo $p$. Products of
private entries $B_{ij}$ with $u_i$ and $z_j$ require $2mn$ multiplication gates.
Another $n+m+1$ affine equations assemble the observed coordinates.
To rule out **[modular wraparound](glossary.md#modular-wraparound)**, where nonzero
integer differences disappear modulo $p$, fix $K$ as an absolute input bound.
The product bound is $K^2$, and the information and parity bounds are $K+mK^2$ and
$K+nK^2$. For each wire of bound $R$, Boolean digits certify the two nonnegative
integers $R+v$ and $R-v$ with sum $2R$. If the digits have width
$t=\max(1,\lceil\log_2(2R+1)\rceil)$, the paper requires $p\ge 2^{t+1}$ for each wire
and $p>2\max(K^2,K+mK^2,K+nK^2,K)$. The first condition makes the range checks hold over
the integers. After lifting the wire values, every gate’s residual is a multiple of $p$.
The second condition bounds its absolute value strictly below $p$, forcing it to zero.
Thus each satisfying *assignment*, including its private wires, lifts to a unique
bounded integer assignment of the core wires.
Different witnesses can still yield the same public ciphertext.
These gates cover the ciphertext arithmetic in the companion proof
protocol.[^cite-field]

> **Worked example. Why the digit bound matters.** For a wire of bound $2$, the range
> gadget uses three digits for each sum.
> At $p=7$, the field equations accept $x=3$, $S^+=5$, and $S^-=6$ because $3+2=5$ and
> $5+6\equiv4\pmod 7$. The residue $3$ has no integer representative in $[-2,2]$. The
> stronger digit bound in the theorem makes congruent sums equal as integers.
> A separate bound does the same job for the lifted arithmetic gates.

## Recovery, Secrecy, and Hardness

### The Fresh-Sign Family Is a One-Time Pad

The general equations specify a decoder for a known $B$. Secrecy depends on how the
sender chooses $B,z,a,u$. Even sampling all the private coefficients uniformly from a
small box need not hide a message.
In the paper’s scalar example with entries in $\{-1,0,1\}$, a predictor given the
ciphertext recovers $z$ on 21 of the 27 equally likely triples $(B,z,u)$. The
**[fresh-sign](glossary.md#fresh-sign-profile)** family chooses the matrix and the
openings together to obtain a different law.[^cite-box]

The scalar case also shows why the number of possible answers can mislead.
For the observed information and parity pair $(1,1)$, two compatible triples give
message coefficient $1$ and one gives $0$. The
**[posterior distribution](glossary.md#posterior-distribution)** gives these answers
probabilities $2/3$ and $1/3$ after seeing that pair.
Counting two possibilities would miss the asymmetry.
Choosing the most frequent message separately at each observation gives the exact
optimum $21/27$ in this example.[^cite-box-optimum]

Fix a public integer matrix $A$ with orthogonal columns of equal squared length $d>0$,
so $A^{\mathsf T}A=dI$. Also fix the exact coordinate $a$. Encode an $n$-bit message as
a vector of signs $s$, using $-1$ for bit zero and $+1$ for bit one.
Sender and receiver share a fresh vector $k$ of $n$ independent uniform secret signs.
Their coordinatewise product is the **[mask](glossary.md#sign-mask)** $\tau=k\odot s$.
Under this sign convention $\tau_j=+1$ means the two input bits agree.
Reading that mask value as zero and $-1$ as one gives ordinary bitwise XOR.[^cite-sign]

The private coupling flips the signs of the columns of $A$. The message and opening are
chosen as follows.

$$

C_k=A\operatorname{diag}(k),\qquad z=ds,\qquad u=C_ks=A\tau .

$$

Substitute into $M_{C_k}$. Since $C_k^{\mathsf T}C_k=dI$, the information block
$ds-C_k^{\mathsf T}C_ks$ vanishes.
The parity block is $C_kds+C_ks=(d+1)A\tau$. This gives both the public ciphertext and
the inverse map to its mask,

$$

b=(a,0,y),\qquad y=(d+1)A\tau,\qquad \tau=\frac{A^{\mathsf T}y}{d(d+1)} .

$$

At fixed public parameters, knowing the ciphertext bytes is equivalent to knowing
$\tau$. The receiver obtains $s=k\odot\tau$. The checked sign decoder also re-encodes
the candidate mask and requires an exact match to the bytes.
The public ciphertext already reveals the openings $a$ and $u=y/(d+1)$ in this profile.
They are the same for every compatible key.
The hidden information is which message goes with that mask, even though the recipient
removes the opening by projection.[^cite-public-opening]

For Figure 1 take $A=[1]$, $d=1$, $a=0$, and $\tau=+1$. Either $k=s=+1$ or $k=s=-1$
gives $y=2$. A transport that keeps $u$ fixed can preserve a message while leaving this
special profile. Encrypting under a *fresh target key* $k'$ in the profile calls for the
prescribed new opening $C_{k'}s$.[^cite-sign-2]

For each fixed $s$, multiplication by $s$ permutes the uniformly sampled keys.
The mask is therefore uniform for every message.
Encoding it reversibly preserves that fact, so observing the bytes leaves *any* message
prior unchanged if the message is independent of the key.
This is Shannon’s perfect secrecy for a one-time pad and costs one fresh shared secret
bit per payload bit.
Under the paper’s uniform message prior the best whole-message guess succeeds with
probability $2^{-n}$. A biased prior would give its own most likely message as the best
guess. The manuscript assumes the sender and receiver already share the fresh
signs.[^cite-reuse]

### The Closest Point Depends on Which Lattice You Supply

The **[closest vector problem (CVP)](glossary.md#closest-vector-problem)** asks for a
nearest point of a specified discrete lattice to a given target.
An oracle for CVP takes a lattice basis *and* a target as inputs.
For any real $b$, let $g_B(v)=P_Bb$. The residual $b-P_Bb$ is perpendicular to the
graph, so for every integer $w$, Pythagoras gives

$$

\|b-g_B(w)\|^2 =\|b-P_Bb\|^2+(w-v)^{\mathsf T}(I+B^{\mathsf T}B)(w-v).

$$

For an arbitrary target $v$ can be fractional.
Projecting onto the real span of $\mathbb Z$ sends $1/2$ to itself, while both $0$ and
$1$ are closest integers.
For an *encrypted integer sample*, $v=z$ is integral and the second term vanishes only
at $w=z$. This proves uniqueness in the generating lattice, regardless of the magnitude
of the perpendicular noise.[^cite-residual]

The manuscript also gives a small example that uses no sign sampler.
One edge carries two coordinates, and the face equation reads one of them.
Reading the horizontal coordinate makes the vertical axis harmonic.
Reading the vertical coordinate makes the horizontal axis harmonic.
Swapping the axes is an isometric cochain equivalence, so the public cohomology tests
agree.
Keep the public vector fixed at $(1,2)$ and the respective projections are $(0,2)$
and $(1,0)$, with integer coefficients 2 and 1 in their own bases.
Each projection is the unique closest lattice point in its presentation.
The same fixed CVP oracle will return both if queried with both bases, and the observer
still lacks the generating choice.[^cite-axis-family]

For the sign family, fix a public mask $\tau$. Each candidate key $k$ gives the message
$s=k\odot\tau$ and the harmonic point $g_{C_k}(ds)=(0,ds,dA\tau)$. Its residual is
$(a,-ds,A\tau)$, of squared norm $a^2+d(d+1)n$. The Gram matrix is $(1+d)I$, so the
squared cost of any other integer coefficient $w$ is

$$

a^2+d(d+1)n+(1+d)\|w-ds\|^2.

$$

Changing one coefficient by one attains the next squared cost, exactly $d+1$ above the
minimum for $n\ge1$. Every key gives the *same* minimum.
In Figure 1 the costs begin at $2$ and $4$ in each lattice.
More generally, a supplied $C_k$ makes even arbitrary-target CVP easy in this family.
Solve for $v=(x+C_k^{\mathsf T}y)/(1+d)$ and round each coordinate to a nearest integer,
allowing either answer at a tie.[^cite-native-cvp]

There are $2^n$ distinct lattices.
Every column of $A$ is nonzero, so different sign keys give different coupling matrices,
and a graph lattice determines its matrix.
The *planes* also have a quantitative separation.
The squared **[chordal distance](glossary.md#chordal-distance)** between two $n$-planes
is half the sum of squared differences between the entries of their orthogonal
projectors. Writing $d_H(k,\ell)$ for the number of sign positions on which the keys
differ, the value here is

$$

d_{\mathrm{ch}}(W_{C_k},W_{C_\ell})^2 =\frac{4d}{(1+d)^2}\,d_H(k,\ell).

$$

Indeed $P_k=G_{C_k}G_{C_k}^{\mathsf T}/(1+d)$. Only its two transposed off-diagonal
blocks vary with the key.
Flipping a column changes it by twice that column, of squared length $4d$. The factor of
two from the two blocks cancels the half in the distance definition.
This measures separation of *known candidate planes*. Even the complete list of their
distances and closest points is the same whichever candidate the sender
used.[^cite-chordal]

![Rows show recovery success for the ciphertext and class, for all candidate closest points added, and for the generating basis supplied.](figures/recovery-views.svg)

*Figure 5. The first two rows give the same success probability, $2^{-n}$. Listing every
nearest point still leaves the generating key unknown.
In the last row the basis identifies which point to read, so recovery succeeds with
probability one. These three views precede release of the operator commitment.*

At each ciphertext the $2^n$ compatible key–message pairs are equally likely under those
uniform draws. Thus the public decoder succeeds with probability $2^{-n}$ even if it has
all the labeled candidate CVP answers.
A recipient supplied the generating basis succeeds with probability one by reading the
signs of the unique answer.
The $2^n$ factor is a ratio of **recovery probabilities**. Both parties can do
arbitrarily much computation in this comparison.[^cite-native-cvp-2]

### What a Disclosure Reveals

The **[finite disclosure](glossary.md#finite-disclosure)** result lets us measure what
an additional observation does.
Partition the compatible states by the disclosed value, choose the most probable target
in each bucket, and add the joint probability of those choices.
For equally likely states this is a count of the most frequent target in each bucket,
divided by the total number of states.
Geoffrey Smith uses the same one-guess criterion in quantitative information flow.
The connection is a way to read the paper’s result, alongside the geometry that
determines which disclosures are available.[^cite-disclosure][^cite-smith]

Fix a fresh-sign mask.
Each key in a bucket corresponds to a different message.
If a deterministic disclosure $L(k)$ takes $M$ distinct values, the best guess can be
right for one key in each bucket, giving success $M/2^n$. Revealing $r$ distinct key
signs gives exactly $2^{r-n}$ and determines those $r$ message signs.

For two bits, Figure 6 compares revealing the first key sign with revealing whether the
key is $(+1,+1)$. Each disclosure leaves two possible answers, so both give average
success $1/2$. After a particular answer arrives, the probability depends on the size of
its bucket. The two buckets need not be equally likely.

![Four sign keys appear in the same order in both rows. Revealing the first sign groups them two and two, with a guessing probability of one half in either group. Asking whether both signs are positive groups them three and one, with guessing probabilities of one third and one. Both averages are one half.](figures/disclosure-partitions.svg)

*Figure 6. Averaging over the possible answers gives the same guessing probability for
both disclosures.
The singleton occurs one quarter of the time and identifies the message
with certainty.*

The last column reveals the number of positive key signs.

| Bits | Mask only | Sign tally |
| ---: | ---: | ---: |
| 1 | $1/2$ | $1$ |
| 2 | $1/4$ | $3/4$ |
| 3 | $1/8$ | $1/2$ |
| 4 | $1/16$ | $5/16$ |

These are exact local counts under the declared uniform independent key and message law.
The formula gives the general result.
The count of positive signs takes $n+1$ distinct values, so its whole-message success
rate is $(n+1)/2^n$ in this experiment.
The local verification record lists the inputs and links to the data.
[Verification record](critical-review.md#exact-arithmetic-replay)

For the actual geometry, the common minimum squared distance discloses nothing extra.
The full residual discloses the entire message through its information block $-ds$. What
the transcript exposes matters as much as how many values it could
return.[^cite-disclosure]

### What Changes When a Commitment Is Public

The protocol has a reason to name the private operator.
A verifier may need to check that two claims refer to the same operator while its matrix
stays private. The public instance contains **three hash values** naming the salted
source credential, the operative matrix with its own private nonce, and the full
ciphertext. The observer also gets the ciphertext bytes.
The source and operative matrices can differ.
A versioned checker given the bounded private witness reconstructs the three names and
checks them. Its [operator **commitment**](glossary.md#operator-commitment) hashes an
unambiguous, domain-tagged encoding of the matrix and a separate 32-byte nonce $r$. A
bare matrix digest would allow a candidate matrix to be checked directly against its
name.[^cite-commit]

Two properties of this record have different proofs.
For **[binding](glossary.md#commitment-binding-and-hiding)**, fix reference operator and
ciphertext names. If an accepted witness at those names gives a different message, the
author shows that two distinct operator preimages or two distinct ciphertext byte
strings have the same hash.
With the same matrix and bytes, exact private recovery forces the same message.
[Authentication](glossary.md#authentication) additionally requires a trusted origin for
the reference names.
For **hiding** with a fixed hash $H$, the paper compares a commitment to the real key
with a commitment to a fixed reference matrix.
In the reference experiment the whole-message guessing rate is $2^{-n}$. An improvement
in the real experiment gives a test distinguishing the two commitments with at least
that improvement in acceptance probability.
This is a **[distinguishing advantage](glossary.md#distinguishing-advantage)** between
the two named experiments.
A numerical bound for a particular hash therefore requires a bound on that
test.[^cite-commit-2]

The numerical result uses a **[classical random oracle](glossary.md#random-oracle)**.
Think of a table that assigns an independent uniform 32-byte value to each new byte
string and returns the same value on repeat queries.
Start the cache empty.
Fix the public profile, source opening, and exact coordinate independently of the
challenge. Draw a fresh uniform $n$-bit key and message independently, and a separate
private uniform 32-byte nonce.
The constructor derives the operator root using this table, hashes the source credential
and ciphertext, and releases the versioned instance and the full ciphertext bytes.
A decoder can use independent randomness and make up to $Q$ adaptive queries to the same
oracle *after release*. Then

$$

\Pr[\text{recover the whole message}]\ \le\ 2^{-n}+(Q+2)2^{-256}.

$$

To see the two terms, first give the operator commitment an independent random value.
In that ideal experiment the rest of the view depends on the mask and independent
randomness. It has the same distribution for every message.
To compare this with the real experiment, the proof accounts for a query reaching the
hidden commitment preimage.
Canonical framing means any one address can match at most one nonce seed.
The bad event is hitting that hidden input address.
A chance equality between two returned digests at different addresses does not count as
that hit. The hidden-seed comparison charges at most $2^{-256}$ per public query,
including the constructor’s **two** public calls for the credential and ciphertext
digests. The private derivation is the operation whose sharing of the table the proof
analyzes. The baseline $2^{-n}$ concerns the message length.
The correction term concerns the nonce length.[^cite-oracle]

The same bound holds for returning all integer coefficients $ds$, allowing the decoder
to report failure. With a deterministic nonce-independent key disclosure of $M$ possible
values, the first term becomes $M/2^n$. In a separate experiment, fix *two messages*
before sampling and use a fair challenge bit to select one.
The absolute difference between the probability of guessing that bit correctly and $1/2$
is at most $(Q+2)2^{-256}$. These results address different questions.
Guessing an entire random string can be unlikely even when some bits are known, which is
why the fixed-pair experiment is a meaningful additional theorem.[^cite-oracle-2]

The paper allows both decoders the same ideal CVP solver, fixed independently of the
challenge coins and sampled byte oracle.
Calling that solver on whatever basis the decoder chooses uses zero byte queries.
Its answers depend only on the inputs to those calls and its fixed choices at ties.
The recipient given that basis uses one CVP call and zero byte queries, or uses the
direct coefficient formula.
A public decoder achieving certainty in the committed experiment would need a byte-query
budget of at least $(1-2^{-n})2^{256}-2$. This lower bound compares two information sets
and counts queries to a particular oracle.
Estimating a work factor for a concrete hash or comparing running times on identical
inputs would require a different proof.[^cite-separation]

### Where Worst-Case Hardness Enters

There is a separate computational question about the full coupled family.
Give the solver an arbitrary integer $B$, integer parity target $y$, and nonnegative
squared-distance threshold $T$, all encoded in binary.
Is there an integer $z$ such that $\|z\|^2+\|y-Bz\|^2\le T$? This is a **decision
problem** about a supplied lattice.
The target $(0,0,y)$ may be any parity target, including one outside the integer
encryption language.[^cite-cvp-reduction]

The proof fits on a few lines.
Given a **[SUBSET SUM](glossary.md#subset-sum)** instance with nonnegative integer
weights $w_1,\ldots,w_n$ and target $q$, take $B$ with first row $w^{\mathsf T}$
followed by the $n$ identity rows, let $y=(q,1,\ldots,1)$, and set $T=n$. The squared
cost becomes

$$

(q-w^{\mathsf T}z)^2+\sum_{i=1}^n\bigl(z_i^2+(1-z_i)^2\bigr).

$$

For integer $z_i$ the parenthesized term is at least one, with equality only at zero or
one. The cost is at most $n$ exactly when those bits choose a subset of sum $q$. The
reduction copies the weights and adds $O(n^2)$ small entries.
Conversely, a yes instance of the lattice problem has a certificate $z$ with
$|z_i|\le\sqrt T$ because the cost includes $\|z\|^2$. A verifier checks its cost in
polynomial bit time.
This proves [NP-completeness](glossary.md#np-completeness) for the stated decision
problem.[^cite-cvp-reduction-2]

A separate reduction handles **search** for a closest vector with any full-column-rank
rational basis $G$ and rational target $t$. Clear denominators jointly.
Now distinct squared costs differ by at least one.
In the coupled family, supply $B=MG$ and target $(0,0,Mt)$. The new cost is
$M^2\|t-Gz\|^2+\|z\|^2$. Choose $M$ large enough that the coefficient penalty at an
original minimizer is below $M^2$. It can then break an original tie, but cannot turn a
nonminimum into a minimum.
For example, in the one-dimensional lattice with basis $[1]$, the target $1/2$ ties
coefficients $0$ and $1$. Clear denominators to basis $[2]$ and target $1$. In this
small example $M=2$ gives $B=[4]$, parity target $2$, and squared costs $4$ and $5$. The
lifted solver finds coefficient $0$, one of the two original minimizers.
The manuscript bounds minimizers using full rank and Cramer’s rule.
The required power of two has an exponent polynomial in the input bit length, so writing
$M$ and the query takes polynomial bit time.
One answer yields an original minimizer.
In both reductions the solver **receives** the constructed lattice.
A reduction to recovery given only the public HCP view remains an open
problem.[^cite-cvp-reduction-3]

> **Pitfall. NP-completeness here is not a security proof.** Both reductions hand the
> solver the lattice and concern the hardest supplied instances.
> An attacker sees only the public description and the ciphertext for a key the sender
> sampled. Hardness for that [average-case](glossary.md#worst-case-and-average-case) view
> needs its own argument, like the fresh-sign secrecy result for its family.

## Research Context and Open Questions

### Research Lineage and the Role of Homotopy

#### Established Results and Direct Precedents

**Closest-vector research separates geometry from computational hardness.** A known
lattice gives a well-defined nearest-point problem.
Karp’s binary knapsack equality problem, now called subset sum, asks whether some
selection of weights adds to a target.
Micciancio encodes the binary choices and the sum constraint in a squared-distance
threshold. Paper 1 adapts that reduction to its full family of graph lattices.
Supplying that lattice in the fresh-sign family gives easy coordinate rounding even for
arbitrary targets.[^cite-cvp-precedents]

**Random oracles make a hash assumption explicit.** Bellare and Rogaway proposed
analyzing protocols by replacing a real hash with a publicly queryable random function.
It answers consistently on repeats, and a new input gets independent randomness.
Canetti, Goldreich, and Halevi showed that security with this idealization cannot in
general be transferred to an arbitrary real-world instantiation.
Paper 1 uses the model to analyze the extra information introduced by a published
operator commitment.
Its fixed-hash reduction and its numerical oracle bound make different claims.
The numerical result concerns one release, a private nonce, a fresh cache and classical
post-release queries.[^cite-oracle-precedents]

#### Judgment on the Contribution

The research contribution lies in the links between three interfaces.
The cochain isomorphism preserves the public tests.
Coordinate transport preserves the openings and message.
The private projector and the byte decoder agree on the integer payload.
Each interface has its own assumptions.
The same example can be traced through all three, from the invariant to the encoded
bytes. The cryptographic guarantee has a narrower scope.
The pad consumes a secret bit per payload bit, the published commitment introduces its
own hiding premise, and the supplied-lattice hardness theorem gives no reduction for the
experiment the public decoder faces.[^cite-transport-3]

#### Interpretation of the Geometry

An abstract cohomology class can survive a change of presentation even as its
representative moves in a fixed coordinate system.
Transport moves the received cochain along with the model and preserves the message
coordinates. If the received cochain stays fixed while the private model changes, the
projected target can change.
Figure 1 holds the cochain fixed and varies the model, so both closest points are
possible decodings under the same public tests.[^cite-public-3]

There is an even simpler symmetry in the fresh-sign example.
Reflect an information axis whenever the two keys disagree in that coordinate, leaving
the parity and exact coordinates alone.
This takes one lattice to the other and preserves distances.
It also fixes the ciphertext, whose information block is zero.
Consequently all these reflections move the possible answers while leaving both the
received vector and the minimum distance unchanged.
This follows directly from the sign formula and gives a geometric reason for the equal
distances. Uniform posterior weights need the sampling argument as well.[^cite-sign-3]

#### Research Implications and Open Hypotheses

Goldreich, Micali, and Wigderson give a concrete precedent for agreement about structure
without revealing the map.
Their graph-isomorphism protocol lets a prover convince a verifier that two graphs are
isomorphic while keeping the isomorphism private.
Its zero-knowledge claim depends on simulating the verifier’s view.
Paper 1 addresses a different interface.
It proves that declared cohomology tests agree across presentations, then analyzes the
ciphertext and commitment in explicitly specified experiments.
A combined protocol would need to account for the verifier’s entire resulting
view.[^cite-gmw]

A richer family might make equivalence useful beyond certifying that a label stays
constant. One test would specify a public invariant that a real verifier needs, show
which changes of presentation preserve it, and measure what those disclosures reveal
about the harmonic target.
A proposed transport token would need an explicit account of what it reveals about the
source and target presentations.
The fresh-sign experiment is a control for that test because its candidate geometry is
explicit and its secrecy has a known baseline.
A separate cryptographic hypothesis would require an efficiently sampled public
experiment, useful key management, and a security argument for its actual transcripts.
Worst-case hardness for a larger class of lattices cannot substitute for that
evidence.[^cite-disclosure-2]

Papers 2 and 3 already point in distinct directions.
Paper 2 uses the relation in proof-carrying transactions and encrypted-record retrieval.
Paper 3 studies Reed–Solomon proximity and relates codeword distance to modular
exactness in one systematic cochain construction.
A combined confidentiality claim would have to account for everything those protocols
add to the public view.[^cite-paper2]

### AI-Assisted Cryptanalysis and Post-Quantum Relevance

#### Observations From Standards and Published Research

NIST’s ML-KEM standard specifies a key-encapsulation mechanism so parties can establish
a shared secret over a public channel.[^cite-ml-kem] ML-DSA specifies digital
signatures.[^cite-ml-dsa] Both use structured lattices.
In 2025 NIST selected HQC, based on a problem from error-correcting codes, as an
additional key-encapsulation design for standardization.
NIST identified mathematical diversity from ML-KEM as a reason for that
selection.[^cite-nist-fourth]

Anthropic reported two different kinds of AI-assisted results in July 2026. One revised
the security estimates of HAWK, an experimental post-quantum signature proposal.
The other improved cryptanalysis of a **reduced-round** version of AES, in which some of
the steps of the standard cipher are omitted for study.
The HAWK team withdrew from NIST’s additional signature call.
The reduced-round result concerns the studied variant.[^cite-anthropic-july]

On November 30, 2026, Anthropic posted four papers on lattice problems.
The authors attribute the discoveries to an internal Claude research model and report a
Lean formalization. One paper gives a quantum algorithm for certain structured lattice
problems, including a version of Module-LWE, whose running time grows more slowly than
prior bounds in a specified large-degree regime.
The Cryptography Incident Review Group (CIRG) assessed the result against the
standardized ML-KEM and ML-DSA parameters.
Those standards keep the degree of each component fixed at 256 and increase the number
of components at higher security levels.
CIRG estimates that the new algorithm requires far more computation at those parameters
than the best previously known attacks.[^cite-anthropic-lattices]

#### Judgment About the Strength of This Evidence

The HAWK example changed an active proposal’s security assessment.
The November result changes the theoretical picture for part of the structured-lattice
design space. Those are different kinds of evidence.
A claim about the growth rate as sizes tend to infinity cannot determine the best method
at a concrete parameter set.
The comparison also depends on the type and scale of computer required.
CIRG recommends continuing the [post-quantum](glossary.md#post-quantum-cryptography)
transition and favors additional designs based on different mathematics.
The July CryptanalysisBench preprint provides a way to measure AI performance on
specified tasks, including scaled-down variants.
Results on those tasks alone give no estimate of a model’s chance of defeating a
production primitive.[^cite-cirg]

#### Interpretation for Homotopical Encryption

An AI-designed solver can exploit patterns in information it receives.
In Paper 1’s ciphertext-only game, the complete distribution is identical for every
message under an independently shared uniform pad.
A better algorithm for CVP therefore leaves the ciphertext-only guessing rate unchanged.
The Hodge geometry makes that missing information visible by giving each possible key
its own uniquely nearest point.
The nonce-bearing transcript is a different game, whose numerical bound counts classical
oracle queries. That proof supplies no quantitative guarantee for a concrete hash under
quantum queries. The construction also starts with the shared pad already in place,
whereas a key-encapsulation mechanism must establish a shared secret across a public
channel.[^cite-native-cvp-3]

#### Implications to Test

A useful result would identify a protocol operation that benefits from preserving a
public invariant across hidden presentations.
The experiment could compare a prototype with an authenticated encrypted record doing
the same job, measuring public bytes, shared-secret requirements, verification time, and
leakage from the full transcript.
If ordinary authenticated encryption plus an existing proof system provides that
operation at comparable cost, the Hodge construction’s demonstrated role remains a
mathematical model of recovery under partial information.

A stronger hypothesis is that a richer family yields a public-key primitive with a
security argument grounded in a problem independent of the assumptions already used in
lattice-based standards.
To support it, a future paper would need to specify its sampled public inputs, show how
honest parties obtain keys, and justify security at concrete parameters under a stated
classical or quantum adversary.
Homotopy can guide the choice of invariants and help structure the proof.
The fresh-sign example establishes neither the independence of a new hardness assumption
nor a key-establishment mechanism.
As a narrower research use, a formal crosswalk gives AI and human reviewers a common
object to audit. An evaluation could compare whether reviewers detect missing hypotheses
and mismatched public views, with independently checked findings and reported negative
results.[^cite-conclusion-2]

## Checking the Claims Against Lean

The review behind this article used the 37-page PDF, its TeX sources, the selected Lean
declarations, and the manuscript’s statement-to-code tables at revision **eac922d4**.
The examples above can be checked by substitution.
At that exact revision, upstream CI compiled the Lean development, checked the CVP
reductions, and ran the byte-recovery examples.
The separate Palomar preflight passed its comparator and challenge-provenance checks on
the 16 selected mechanism statements.
This review inspected the source and those upstream records.
The local verification record reports the rerun of the finite checks.
The Lean crosswalk traces 20 groups of claims.
For the complexity theorem, an
**[encoded machine realization](glossary.md#encoded-machine-realization)** means an
implementation of the reduction or verifier on a specified machine acting on binary
inputs. The theorem in Lean takes polynomial-time realizations as premises.
Appendix A maps the paper’s numbered statements to Lean
declarations.[^cite-lean-sources]

[Interactive Lean crosswalk](lean-crosswalk.html) ·
[Critical review](critical-review.md)

| Claim | What to inspect |
| --- | --- |
| The public class is shared and the private harmonic point is recovered | Compare the two commuting coboundary identities with the projection of $M_B(a,z,u)$. [Cochain semantics][semantic-lean] · [Coupled geometry][geometry-lean] |
| Every accepted byte string is generated for that matrix | Follow the exact rational inverse through parsing, integer membership, and reconstruction of the opening. [Byte recovery][byte-lean] · [Runnable examples][demo] |
| The finite-field equations recover bounded integers | Check the hypotheses on every wire and on the modulus in the unique-lift theorem. [Field range proof][field-lean] |
| $2^n$ possible generators give the stated guessing rates | Compare the input to the supplied-basis decoder with the ciphertext-only input, then inspect what changes on release of the commitment. [CVP comparison][separation-lean] · [Finite disclosures][disclosure-lean] · [Random-oracle experiment][oracle-lean] |
| Unrestricted supplied-lattice decision is NP-complete | Lean covers the direct reduction and bounded certificates. Its class-level theorem takes SUBSET SUM hardness and polynomial-time single-tape implementations of the encoded reduction and verifier as premises. The manuscript gives the classical bit-complexity argument. [Reduction][subset-lean] · [Class-level theorem][complexity-lean] |

## Document Tooling

This explainer follows the [Practical Prose][practical-prose] writing and editing
guidelines. [KPress][kpress] typesets the Markdown source for the web and PDF editions.

## Source Notes

[^cite-cvp-precedents]: [Karp, problem 18](https://doi.org/10.1007/978-1-4684-2001-2_9),
    [Micciancio, §3](https://cseweb.ucsd.edu/~daniele/papers/CVPP.pdf), and
    [Paper 1, §4.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L142-L250).

[^cite-oracle-precedents]: [Bellare and Rogaway, 1993](https://www.cs.ucdavis.edu/~rogaway/papers/ro-abstract.html),
    [Canetti, Goldreich, and Halevi](https://eprint.iacr.org/1998/011),
    [Paper 1, Theorems 3.12–3.14](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex),
    and
    [the oracle experiment](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

[^cite-ml-kem]: [NIST FIPS 203, Module-Lattice-Based Key-Encapsulation Mechanism](https://csrc.nist.gov/pubs/fips/203/final).

[^cite-ml-dsa]: [NIST FIPS 204, Module-Lattice-Based Digital Signature Algorithm](https://csrc.nist.gov/pubs/fips/204/final).

[^cite-lean-sources]: [Paper 1, Appendix A](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/appendices.tex),
    [Lean CI at the reviewed revision](https://github.com/what-social-construct/homotopical-encrypt/actions/runs/46356695423/job/141642364171),
    [the Palomar report](https://github.com/what-social-construct/homotopical-encrypt/actions/runs/46356722861/artifacts/15348871861),
    and
    [the challenge and solution guide](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Palomar/PaperOne/Mechanism/README.md).

[^cite-intro]: [Van der Vlugt’s introduction](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/01-introduction.tex)
    and
    [the recovery comparison (§4.7)](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L557).

[^cite-conclusion]: [Paper 1’s conclusion](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/04-conclusion.tex)
    and
    [the proof-carrying construction in Paper 2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/construction.pdf).

[^cite-primitives]: [Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex)
    and
    [Hansen and Ghrist, *Toward a Spectral Theory of Cellular Sheaves*](https://arxiv.org/abs/1808.01513).

[^cite-primitives-2]: [Primitives and cochain model](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex).

[^cite-primitives-3]: [Hodge decomposition, Proposition 1.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex).

[^cite-primitives-4]: [Hodge encryption, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex).

[^cite-graph]: [Construction, §3.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L23-L122)
    and
    [Cellular stalk maps in Lean](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Sheaf/HCPCoupledFamily.lean).

[^cite-graph-2]: [Propositions 3.1–3.2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L23-L122).

[^cite-bytes]: [Private recovery and normal equations, §3.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L253-L345).

[^cite-public]: [Definition 2.8 and Proposition 2.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex)
    and
    [The coupled class, Theorem 3.3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L123-L252).

[^cite-helfer]: [Helfer, *First-order homotopical logic*](https://arxiv.org/abs/1908.08944) and
    [Public and hidden data, §2.1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex).

[^cite-public-2]: [Definitions 2.1–2.7 and Proposition 2.10](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex).

[^cite-transport]: [Theorem 3.3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L123-L252).

[^cite-transport-2]: [Propositions 3.4–3.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L123-L252).

[^cite-hodge-figure]: [Worked example for the canonical formats](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L331-L344).

[^cite-bytes-2]: [Canonical encodings and Proposition 3.6](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L253-L345).

[^cite-byte-lean]: [All-input decoder correspondence](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Storage/CoupledRecovery.lean).

[^cite-field]: [Bounded field refinement, Proposition 3.7](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L346-L402).

[^cite-box]: [Scalar sampling diagnostic, §3.6](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L404-L458).

[^cite-sign]: [Fresh-sign construction, §3.7](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L459-L580).

[^cite-sign-2]: [Proposition 3.8 and fresh-sign recovery](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L459-L580)
    and
    [Transport and fresh openings](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L581-L657).

[^cite-reuse]: [Paper 1, §3.8](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L581-L657)
    and
    [Shannon, *Communication Theory of Secrecy Systems*](https://www.cs.virginia.edu/~evans/greatworks/shannon1949.pdf).

[^cite-residual]: [Propositions 4.2–4.3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L62-L140).

[^cite-axis-family]: [Proposition 4.8 and Corollary 4.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L338-L437).

[^cite-box-optimum]: [Paper 1, scalar sampler and predictor](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L435-L454).
    The optimum follows by counting each target at each observation and choosing a most
    frequent target. See the
    [local verification record](critical-review.md#exact-arithmetic-replay).

[^cite-public-opening]: [Paper 1, public ciphertext and key reuse](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L580-L608).

[^cite-smith]: [Geoffrey Smith, *On the Foundations of Quantitative Information Flow*, §4, Definition 3](https://cs.au.dk/~askarov/lbs-course/2017/reading/fossacs09.pdf#page=10),
    defines conditional vulnerability as the expected best one-guess success over
    observations. See
    [§5, the single-value test](https://cs.au.dk/~askarov/lbs-course/2017/reading/fossacs09.pdf#page=12)
    for a related skewed partition.

[^cite-native-cvp]: [Proposition 4.11](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L557)
    and
    [Orthogonal fresh-sign lattices, §4.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L142-L250).

[^cite-chordal]: [Chordal separation, Proposition 3.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L538-L562).

[^cite-native-cvp-2]: [Proposition 4.10 and finite recovery, §4.7](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L557).

[^cite-disclosure]: [Optimal finite disclosure, Proposition 4.12](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L501-L557).

[^cite-commit]: [Committed instance, §3.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex).

[^cite-commit-2]: [Proposition 3.11 and Theorem 3.12](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-commitment.tex).

[^cite-oracle]: [Theorem 3.13 and proof](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex)
    and
    [VCVio hidden-seed lemma](https://github.com/Verified-zkEVM/VCVio/blob/a95ea922181968f96cbd2e668be6aef6892c67dc/VCVio/OracleComp/QueryTracking/RandomOracle/HiddenSeed.lean).

[^cite-oracle-2]: [Theorem 3.14 and Corollary 3.15](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

[^cite-separation]: [Theorem 4.13](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L558-L596).

[^cite-cvp-reduction]: [Corollary 4.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L142-L250).

[^cite-cvp-reduction-2]: [Paper 1, Corollary 4.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L142-L250),
    [Karp’s SUBSET SUM source](https://doi.org/10.1007/978-1-4684-2001-2_9), and
    [Micciancio’s related CVP reduction](https://cseweb.ucsd.edu/~daniele/papers/CVPP.pdf).

[^cite-cvp-reduction-3]: [Proposition 4.4 and bit-size argument](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L142-L250)
    and
    [Author’s stated open problem](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/README.md#next-mathematical-work).

[^cite-shannon]: [Shannon, §10, Theorem 6](https://www.cs.virginia.edu/~evans/greatworks/shannon1949.pdf)
    and
    [Paper 1, Proposition 4.10](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L557).

[^cite-ggh]: [Goldreich, Goldwasser, and Halevi, *Public-Key Cryptosystems from Lattice Reduction Problems*](https://eprint.iacr.org/1996/016).

[^cite-spectral-sheaves]: [Hansen and Ghrist, *Toward a Spectral Theory of Cellular Sheaves*, Theorem 3.1](https://arxiv.org/pdf/1808.01513#page=10)
    and
    [Paper 1, §1](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex).

[^cite-helfer-2]: [Helfer, Theorem 12.3](https://arxiv.org/abs/1908.08944),
    [Paper 1, Proposition 2.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex),
    and
    [Paper 1, Theorem 3.3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L123-L252).

[^cite-ajtai]: [Ajtai and Dwork](https://doi.org/10.1145/258533.258604),
    [Regev, §1 and abstract](https://cims.nyu.edu/~regev/papers/qcrypto.pdf), and
    [Paper 1, §4.4](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L142-L250).

[^cite-gentry]: [Gentry’s thesis, §1.1](https://crypto.stanford.edu/craig/craig-thesis.pdf) and
    [Paper 1, Propositions 3.4–3.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L123-L252).

[^cite-transport-3]: [Paper 1, Theorem 3.3 and Propositions 3.4–3.5](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L123-L252),
    [Exact byte recovery](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L253-L345),
    and
    [Research questions in the project README](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/README.md#next-mathematical-work).

[^cite-public-3]: [Paper 1, Proposition 2.9](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex)
    and
    [Projection and transport](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L123-L252).

[^cite-sign-3]: [Fresh-sign formula](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-coupled-encryption.tex#L459-L580)
    and
    [Paper 1, Proposition 4.11](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L557).

[^cite-gmw]: [Goldreich, Micali, and Wigderson, §2.2](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/GMW91/GMW91.pdf),
    [Paper 1, public data](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-harmonic-cochain-problem.tex),
    and
    [One-use oracle experiment](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex).

[^cite-disclosure-2]: [Paper 1, finite disclosure](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L501-L557)
    and
    [Project research questions](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/README.md#next-mathematical-work).

[^cite-paper2]: [Paper 2](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper2/construction.pdf),
    [Paper 3](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper3/main.pdf),
    and
    [Paper 1, conclusion](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/04-conclusion.tex).

[^cite-nist-fourth]: [NIST’s fourth-round report](https://doi.org/10.6028/NIST.IR.8545).

[^cite-anthropic-july]: [Anthropic’s report](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)
    and
    [HAWK status reported at NIST’s threshold workshop](https://csrc.nist.gov/csrc/media/presentations/2026/tcpt3-2a2/images-media/tcpt3-2a2-slides-Kettle--C-Hoffmann.pdf#page=7).

[^cite-anthropic-lattices]: [Anthropic’s four manuscripts and formal statements](https://github.com/anthropics/formal-math/tree/main/lattices)
    and [CIRG’s initial assessment](https://cirg.org/statements/1/).

[^cite-cirg]: [CIRG’s recommendations and scaling notes](https://cirg.org/statements/1/)
    and [CryptanalysisBench, abstract](https://arxiv.org/abs/2607.18538).

[^cite-native-cvp-3]: [Paper 1, Proposition 4.10 and §4.7](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/03-cvp-comparison.tex#L438-L557),
    [Operator experiment](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/operator-random-oracle.tex),
    and [ML-KEM’s specified interface](https://csrc.nist.gov/pubs/fips/203/final).

[^cite-conclusion-2]: [Paper 1, open questions](https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/04-conclusion.tex)
    and
    [Anthropic’s statement-to-model review boundary](https://github.com/anthropics/formal-math/tree/main/lattices).

[paper]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/main.pdf
[author-repo]: https://github.com/what-social-construct/homotopical-encrypt
[oversight]: https://squaremath.org/profiles/joshua-levy.html
[practical-prose]: https://github.com/jlevy/practical-prose
[kpress]: https://github.com/jlevy/kpress
[primitives]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/papers/paper1/sections/02-primitives.tex
[byte-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Storage/CoupledRecovery.lean
[demo]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Storage/CoupledRecovery/Demo.lean
[semantic-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledSemantics.lean
[geometry-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledGeometry.lean
[field-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Transfer/PathSignature/NativeCircuitRanges.lean
[separation-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledRecoverySeparation.lean
[disclosure-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/FiniteRecovery/Native.lean
[oracle-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/Protocol/Transfer/PathSignature/NativeCommittedRandomOracle.lean
[subset-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledCVPDecision.lean
[complexity-lean]: https://github.com/what-social-construct/homotopical-encrypt/blob/eac922d4b54a6375f53bac0bb1522dec5c4dbd09/lean/HCP/CoupledCVPComplexity.lean

<!-- This document follows common-doc-guidelines.md.
See github.com/jlevy/practical-prose and review guidelines before editing.
-->
