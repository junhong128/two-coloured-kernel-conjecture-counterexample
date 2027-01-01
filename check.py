"""All simple cycles, reachability with two colours and exhaustive kernel checks."""
from itertools import combinations


def arcs(rows):
    result = {}
    for vertices, colours in rows:
        assert vertices[0] == vertices[-1] and len(vertices) == len(colours)+1
        for a, b, c in zip(vertices, vertices[1:], colours):
            assert a != b and (b, a) not in result
            assert result.setdefault((a, b), c) == c
    return result


def check(edges, projection, missing, lengths, exhaustive=True):
    vertices = set(projection)
    assert {x for edge in edges for x in edge} == vertices
    outgoing = {x: [] for x in vertices}
    for (a, b), c in edges.items():
        outgoing[a].append((b, c))
    cycles = []
    on_cycle = set()

    def visit(path, colours):
        start = path[0]
        for b, c in outgoing[path[-1]]:
            if b == start:
                assert len(colours | {c}) <= 2
                cycles.append(len(path))
                on_cycle.update(zip(path, path[1:]+[start]))
            elif b > start and b not in path:
                visit(path+[b], colours | {c})

    for x in vertices:
        visit([x], set())
    assert sorted(cycles) == sorted(lengths) and on_cycle == set(edges)
    reach = {x: {x} for x in vertices}
    assert set(edges.values()) <= set(range(4))
    for pair in combinations(range(4), 2):
        for x in vertices:
            found = {x}
            todo = [x]
            while todo:
                for y, colour in outgoing[todo.pop()]:
                    if colour in pair and y not in found:
                        todo.append(y)
                        found.add(y)
            reach[x].update(found)
    for x in vertices:
        assert vertices-reach[x] == {y for y in vertices
                                     if str(projection[y]) in missing[projection[x]]}
    if exhaustive:
        kernels = []
        for count in range(1, len(vertices)+1):
            for choice in combinations(vertices, count):
                S = set(choice)
                if all(reach[v] & S == {v} for v in S) and all(reach[v] & S for v in vertices-S):
                    kernels.append(choice)
        assert not kernels
    print(len(vertices), "vertices,", len(edges), "arcs, cycles", sorted(cycles),
          "all subsets checked" if exhaustive else "projection checked")


A = arcs([([4,0,7,4], [0,1,0]), ([1,5,8,1], [2,3,2]),
          ([3,6,8,3], [3,1,3]), ([8,0,7,2,6,8], [1,1,1,2,1])])
check(A, {i: i for i in range(9)}, ["3","0247","34","145","13568","4","","3",""], [3,3,3,5])
T = arcs([([0,2,3,4,5,0], [2,1,1,1,2]), ([0,1,8,0], [2,2,3]),
          ([2,6,9,2], [3,3,3]), ([3,7,10,3], [0,0,0])])
original = {i: {8:1, 9:6, 10:7}.get(i, i) for i in range(11)}
miss = ["7","3457","","6","67","7","017","0126"]
check(T, original, miss, [5,3,3,3])
for g in (5, 6, 8, 11):
    projection = original.copy()
    expanded = {}
    for (x, y), c in T.items():
        if x in {1, 4, 6, 7}:
            for j in range(g-(5 if x == 4 else 3)):
                new = len(projection)
                projection[new] = projection[x]
                expanded[x, new] = c
                x = new
        expanded[x, y] = c
    assert len(projection) == 4*g-3 and len(expanded) == 4*g
    check(expanded, projection, miss, [g]*4, exhaustive=False)
