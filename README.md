# Two-Coloured Kernels Can Fail at Arbitrarily Large Girth

**JunHong Ong** · [GitHub](https://github.com/junhong128)

**v0.1.0 · Preliminary mathematical note · 1 January 2027**

A **nine-vertex oriented graph** uses four arc colours. Every arc lies on a directed cycle, every directed cycle uses at most two colours, and there is no kernel for paths using at most two colours. This answers the $k=2$ case of [Galeana-Sánchez, Llano and Montellano-Ballesteros, Conjecture 19](https://arxiv.org/pdf/1201.2712v1#page=13).

A second construction gives strongly connected oriented cacti with every cycle of any prescribed common length $g\ge5$. The [earlier public construction for $k\ge3$](https://github.com/kolinhuang0427/open-math-results/blob/main/targets/galeana-1201.2712-kcol-kernel-cycle/COUNTEREXAMPLE.md) treats the other negative cases.

[Read the argument](derivation.md) · [Methods and scope](method.md)

## Reproduce the checks

Run the commands from the repository root with assertions enabled. The recorded Python runs used CPython 3.12.16. The program uses only the Python standard library.

| Command | What it checks | Saved output |
|---|---|---|
| `python3 check.py` | Verify both base graphs and four stretched examples | [check-output.txt](check-output.txt) |

## Review status

The arbitrary-girth result uses the stretching lemma. Nine vertices give an upper bound on the minimum order. The claim here is confined to k = 2 and to the arXiv statement. The journal version has not been compared.

Claude and Codex developed the mathematical arguments and verification code. The later checks used the proposed results. Independent human review is pending. No priority claim is made.
