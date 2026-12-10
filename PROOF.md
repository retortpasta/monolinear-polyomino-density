# A finite trap for mirror curves

**Question.** Montgomery's [OEIS A397065](https://oeis.org/A397065) records the number of free polyominoes with one mirror-curve loop and suggests their proportion might tend to zero. For the precise entry text see the [OEIS data mirror](https://github.com/oeis/oeisdata/blob/main/seq/A397/A397065.seq). Free polyominoes here are nonempty side-connected unions of square lattice cells, holes allowed, up to translations and all eight square symmetries. A fixed polyomino is identified up to translations alone.

In each cell draw the four segments joining consecutive side midpoints. At a shared side continue straight; at a boundary side reflect specularly. The pairings give disjoint circuits **of segments**: geometric intersections are not junctions. Let `L(P)` be the number of unoriented circuits.

**Theorem.** There are `c>0` and `0<q<1` such that for all sufficiently large `n`, at most a fraction `8q^n` of the free `n`-cell polyominoes have `L(P) ≤ cn`. In particular the proportion with a single circuit tends to zero exponentially.

## The eight-site pattern

Write each cell by its lower-left lattice point. Insist that

- `B = {(0,0),(1,0),(0,1),(1,1)}` are occupied;
- `V = {(-1,0),(0,-1),(2,1),(1,2)}` are unoccupied.

All other cells are unrestricted. In every occurrence, the orbit visits these four reflection points in cyclic order:

```
(2,3/2) -> (3/2,2) -> (0,1/2) -> (1/2,0) -> (2,3/2).
```

The successive displacement vectors have signs `(-,+),(-,-),(+,-),(+,+)`. The four reversals take place at the right, top, left, and bottom of the occupied block. The adjacent cell beyond each such midpoint is respectively `(2,1),(1,2),(-1,0),(0,-1)`, hence absent. The other crossed sides are between occupied cells. No grid vertex is hit. The two short and two long legs traverse eight elementary segments in all. The orbit is unaffected by any occupancy outside the pattern.

The bounding box of this particular orbit is exactly `[0,2] × [0,2]`; hence distinct translates give distinct unoriented orbits even if pattern supports overlap. Thus `L(P) ≥ T(P)`, where `T(P)` is the number of **translates** of this fixed, unrotated occupied/vacant pattern. It is a proper pattern: the block with the sites `(2,0), …, (m,0)` adjoined avoids the forbidden sites and gives arbitrarily large connected site animals.

## Counting and symmetry

Let `F_n` count all fixed animals and let `λ = lim F_n^(1/n)` be their square-lattice growth constant. Apply Neal Madras, [*A pattern theorem for lattice clusters*](https://arxiv.org/pdf/math/9902161), Theorem 2.1 with unit weights and Proposition 3.1 (site animals on the hypercubic lattice). The theorem gives `c>0` such that the fixed-animal count `H_n` with at most `cn` translates of our proper pattern satisfies `limsup H_n^(1/n) < λ`. Consequently some `q<1` satisfies `H_n/F_n ≤ q^n` for every sufficiently large `n`.

The property `L(P) ≤ cn`, unlike the number of occurrences of our *oriented* pattern, is invariant under all eight symmetries. Every fixed representative with that property belongs to the exceptional set counted by `H_n`. Since each free shape gives between one and eight fixed shapes, the count of exceptional free shapes is at most `H_n` and the total free count is at least `F_n/8`. Dividing proves the theorem. For sufficiently large `n`, one loop is at most `cn`.

## Relation to prior work

The argument is an application, not an improvement, of Madras's theorem. [Hemmer](https://arxiv.org/abs/2609.16533) studies diagonal billiards in Young diagrams and proves there that the proportion with at most a given fixed number of orbits tends to zero; the ensemble here is all free polyominoes, not partitions. General graph-theoretic connections between left-right circuits and spanning trees go back at least to [Braverman, Kulkarni & Roy](https://eccc.weizmann.ac.il/report/2007/035/); no loop/nullity identity is needed here. No claim of priority, monotonicity of the finite-size fraction, or solution of the entire enumeration problem is made.

Prepared for Yusuke Saito with OpenAI Codex. AI-assisted, not peer-reviewed.
