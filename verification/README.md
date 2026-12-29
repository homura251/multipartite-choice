# What can be checked mechanically

Run `python -B verification/check.py` in the repository root. The scripts need Python 3.10+ and no third-party packages, downloads or solver. The checks raise exceptions on failure, including when Python optimizations are enabled.

| File | What it checks | Manuscript |
| --- | --- | --- |
| [cover_bounds.py](cover_bounds.py) | 119 radical comparisons by squaring nonnegative rationals, the tail induction, bounds for full columns, both price restrictions, all six choices of slope | Lemmas 5–7 |
| [scales.py](scales.py) | Bounds after removing common colours, the exponential tail at the worst endpoint and its monotonicity, the palette size estimates, exceptional cover inequalities and exchange margins | Sections 5–6 |
| [planes.py](planes.py) | All lines, parallel classes used for small parts, pairs with repetitions, the three field orders and the integer arithmetic of the example at $k=10^{110}$ | Proposition 4 and Theorem 1 |
| [exchanges.py](exchanges.py) | A constructive version of the two swaps, tested on 180 deterministic instances satisfying the density hypotheses | End of Section 6 |

## Inspect the small certificate

In [order5.json](order5.json), point $(x,y)$ has index $5x+y$ with coordinates between 0 and 4. Each inner array lists the **excluded** groups of colours for a single vertex. With $25\mid k$, each point represents $2k/25$ colours. All lists have $20(2k/25)$ entries. The five small-part arrays partition the point set. Every unordered pair of point indices, allowing repetition, occurs in one of the 30 large-part arrays. This is a 25-point description independent of the value of $k$.

For a manual example, points 7 and 19 are $(1,2)$ and $(3,4)$. The line $y=x+1$ in arithmetic modulo 5 has indices $1,7,13,19,20$. Its vertex excludes both groups. The same check for all 325 pairs certifies the obstruction to using two colours on that part.

## What still depends on the proof

The scripts do not search over all list assignments. In particular, deriving a common price vector by convex separation, interpreting a pool assignment using Hall's theorem, and deducing that almost all parts have a common palette are mathematical steps. The tests of the exchanges illustrate the construction and check for implementation errors. Their general validity follows from the counting argument in the manuscript.

The main checks should finish with `All finite checks passed.` Exact swap counts may vary with the Python version. The arithmetic checks use no floating-point tolerances.
