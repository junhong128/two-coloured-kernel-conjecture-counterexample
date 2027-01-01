# Four colours suffice at k = 2, even at arbitrarily large girth

[Galeana-Sánchez, Llano and Montellano-Ballesteros, arXiv v1, §4.3, Conjecture 19](https://arxiv.org/pdf/1201.2712v1#page=13) asks for a $k$-coloured kernel whenever every arc belongs to a directed cycle and each directed cycle uses at most $k$ colours. Here $k=2$. A vertex reaches another if a directed path uses at most two distinct colours. A kernel is a nonempty set in which no two distinct members reach one another in either direction, and every outside vertex reaches some member. Repeated vertices can be removed from a walk without introducing colours.

**Result.** The conjecture fails at $k=2$ on nine vertices with no opposite arcs. It also fails on strongly connected oriented cacti of maximum undirected degree four with **every cycle of any one prescribed length $g\ge5$**. In particular the underlying graph may be bipartite with arbitrarily large girth. The case $k=1$ is Theorem 10 of the source. The [public 29 December 2026 proof](https://github.com/kolinhuang0427/open-math-results/blob/main/targets/galeana-1201.2712-kcol-kernel-cycle/COUNTEREXAMPLE.md) treats $k\ge3$. Its central triangle has three colours, so specializing it does not give the case here.

## The nine-vertex witness

Each row lists a directed cycle with the colours in order. Retain shared arcs just once.

| Cycle | Colours |
|---|---|
| $4,0,7,4$ | 0,1,0 |
| $1,5,8,1$ | 2,3,2 |
| $3,6,8,3$ | 3,1,3 |
| $8,0,7,2,6,8$ | 1,1,1,2,1 |

These are all cycles. A cycle using 4 or 5 must finish the corresponding triangle, as 0 has only successor 7 and 5 has only predecessor 1 with 1 entered from 8. One using 3 must take $8,3,6,8$. What remains is the five-cycle. Every arc occurs, and the graph is strong.

For a short check, compute reachability in each of the six two-colour subgraphs and take the union. The vertices **missed** from sources $0$ through $8$ in order, excluding the source itself, are

    {3}, {0,2,4,7}, {3,4}, {1,4,5}, {1,3,5,6,8}, {4}, {}, {3}, {}.

Every target is missed somewhere. The only mutually missing pairs are $\{1,4\},\{3,4\},\{4,5\}$. They are missed by 3, 2, 3 respectively, and contain no independent triple. Hence there is no kernel.

## An arbitrary cycle length

Take the eleven-vertex cactus $T$ with the following cycles.

| Cycle | Colours |
|---|---|
| $0,2,3,4,5,0$ | 2,1,1,1,2 |
| $0,1,8,0$ | 2,2,3 |
| $2,6,9,2$ | 3,3,3 |
| $3,7,10,3$ | 0,0,0 |

All arcs lie on cycles and only these cycles occur, even in the underlying graph. The three pairs $(1,8),(6,9),(7,10)$ are twins for two-colour reachability. They reach each other and have identical reachability to and from outsiders. Identifying each pair by its first label, the missed sets at sources $0$ through $7$ are

    {7}, {3,4,5,7}, {}, {6}, {6,7}, {7}, {0,1,7}, {0,1,2,6}.

Again every target is missed. The mutually missing pairs $\{0,7\},\{1,7\},\{6,7\}$ have outside witnesses 6, 6, 4. The quotient has no kernel. A kernel upstairs would select at most one representative per twin class and project to a kernel, which proves the claim for $T$.

**Stretching lemma.** Suppose $v$ has exactly one incoming and one outgoing arc, of the same colour, and lies on a cycle using at most two colours. Replace it by a directed chain of any positive number of vertices. Keep the boundary arcs and give each internal arc their colour. All chain vertices reach each other around the expanded cycle. Paths between outsiders project and lift without changing their colour sets. A path entering or leaving the chain already uses that colour at the boundary, so any chain vertex can stand for $v$ with precisely the same outside relations. Projecting a kernel again gives a kernel of the old graph. The simple cycles correspond under contraction, with unchanged colour sets.

Apply the lemma at $4,1,6,7$ to lengthen the respective cycles to $g$. The resulting graph has $4g-3$ vertices and $4g$ arcs. The same argument permits independent prescribed lengths at least $5,3,3,3$. It proves nonexistence without a new search at any length.

## Verification

The [checker](check.py) reconstructs the two graphs directly from their cycles. It compares every missed set and exhausts all nonempty subsets on the two base graphs. For the expanded graphs it verifies the projected relation at four common lengths. [Recorded output](check-output.txt). The argument needs no assertion of minimum order. The [journal version](https://doi.org/10.1016/j.dam.2012.04.019) has not been compared.
