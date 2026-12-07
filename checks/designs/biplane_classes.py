# Optional (needs `pip install pynauty`): the three 2-(16,6,2) biplanes in data/biplanes16.json are valid and
# pairwise non-isomorphic (automorphism group orders 11520, 768, 384).
import json, os, itertools, pynauty
from collections import Counter
Bs=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"data","biplanes16.json")))
certs=set()
for n,B in enumerate(Bs,1):
    c=Counter(p for b in B for p in itertools.combinations(b,2)); assert len(c)==120 and set(c.values())=={2}
    adj={i:[] for i in range(32)}
    for j,b in enumerate(B):
        for p in b: adj[p].append(16+j)
    g=pynauty.Graph(32,adjacency_dict=adj,vertex_coloring=[set(range(16)),set(range(16,32))])
    certs.add(pynauty.certificate(g)); print(f"biplane16_{n}: |Aut| = {int(pynauty.autgrp(g)[1])}")
assert len(certs)==3; print("three pairwise non-isomorphic biplanes")
