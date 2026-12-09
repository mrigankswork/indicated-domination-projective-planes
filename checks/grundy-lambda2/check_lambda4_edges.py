"""DESIGNS.md Theorem 12, case (4,4): on 7 vertices there are no two families E, F of four edges each,
all eight distinct, with every edge of E meeting every edge of F in exactly one vertex."""
import itertools
edges = list(itertools.combinations(range(7), 2))
count = 0
for E in itertools.combinations(edges, 4):
    compatible = [f for f in edges if f not in E and all(len(set(f) & set(e)) == 1 for e in E)]
    if len(compatible) >= 4:
        count += 1
print("edge families E admitting four compatible edges:", count)   # expected: 0
