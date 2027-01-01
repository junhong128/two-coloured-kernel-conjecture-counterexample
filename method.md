# How to check the result

**Two-Coloured Kernels Can Fail at Arbitrarily Large Girth** · v0.1.0 · 1 January 2027

## Reproduction

Run the commands from the repository root with assertions enabled. The recorded Python runs used CPython 3.12.16. The program uses only the Python standard library.

```sh
python3 check.py
```

### Verify both base graphs and four stretched examples

[check.py](check.py) · [Recorded output](check-output.txt)

Build each graph from the displayed cycles, reject opposite arcs, enumerate directed simple cycles from their least vertex and check arc coverage. Take the union of the six two-colour reachability relations. Compare the missed sets and exhaust nonempty subsets on the two base graphs. On the larger graphs check the full relations against the projected table.

## Limits

The arbitrary-girth result uses the stretching lemma. Nine vertices give an upper bound on the minimum order. The claim here is confined to k = 2 and to the arXiv statement. The journal version has not been compared. See [the mathematical note](derivation.md) for definitions, proofs and references.

## Provenance

Claude supplied the two base examples. Codex checked the missed sets and extended the cactus example to arbitrary common cycle lengths. Claude and Codex developed the mathematical arguments and verification code. The later checks used the proposed results. Independent human review is pending. No priority claim is made.
