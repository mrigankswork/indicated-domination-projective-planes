#!/usr/bin/env python3
"""Claude's independent check of Sol's 78 triplane inputs (2-(25,9,3)).

Usage: python3 -I checks/verify_triplanes.py <spence-25-9-3.txt> <25_9_3.gz> <data dir>

Checks, with my own parsers (Sol's prepare_designs.py was not read or run):
 1. every data/sol-spence25-*.json and data/sol-library25-*.json is a 2-(25,9,3) design with 25 blocks;
 2. sol-spence25-NN has exactly the blocks of Spence's matrix NN (rows read as blocks; also reports columns);
 3. sol-library25-NN has exactly the blocks of catalogue line NN (1-based) of 25_9_3.gz;
 4. the 78 Sol inputs are pairwise non-isomorphic as designs (point->point bijections mapping blocks to blocks),
    via nauty canonical certificates (pynauty) of the incidence graph with points and blocks in separate colour
    classes; my own triple-intersection invariant is reported alongside as a nauty-free partial check;
    every positive match (Spence design ~ catalogue design) is confirmed by an explicit point bijection
    built from the two canonical labelings and checked block by block.
 5. the 78 catalogue designs are pairwise non-isomorphic, and every Spence design is isomorphic to one of them.
"""
import glob
import gzip
import itertools
import json
import os
import re
import sys
from collections import Counter

import pynauty


def parse_spence(fn):
    rows = [ln.strip() for ln in open(fn) if re.fullmatch(r"[01]{25}", ln.strip())]
    assert len(rows) == 40 * 25, len(rows)
    mats = [rows[25 * i:25 * i + 25] for i in range(40)]
    as_rows = [sorted(tuple(j for j, c in enumerate(r) if c == "1") for r in m) for m in mats]
    as_cols = [sorted(tuple(i for i in range(25) if m[i][j] == "1") for j in range(25)) for m in mats]
    return as_rows, as_cols


def parse_catalogue(fn):
    out = []
    for ln in gzip.open(fn, "rt"):
        f = ln.split()
        v, b = int(f[0]), int(f[1])
        assert (v, b) == (25, 25) and len(f) == 2 + b
        out.append(sorted(tuple(i for i in range(v) if (int(h, 16) >> i) & 1) for h in f[2:]))
    return out


def is_design(blocks, v=25, k=9, lam=3):
    if len(blocks) != 25 or any(len(set(B)) != k or not set(B) <= set(range(v)) for B in blocks):
        return False
    c = Counter(e for B in blocks for e in itertools.combinations(sorted(B), 2))
    return len(c) == v * (v - 1) // 2 and set(c.values()) == {lam}


def invariant(blocks):
    """Isomorphism invariant of a design (points map to points, blocks to blocks)."""
    v = 25
    # bitmasks: pm[p] = blocks through p, bm[j] = points of block j
    pm = [sum(1 << j for j, B in enumerate(blocks) if p in B) for p in range(v)]
    bm = [sum(1 << p for p in B) for B in blocks]

    def profile(masks):
        # per element x: histogram over pairs {y,z} of others of popcount(x & y & z)
        out = []
        for x in range(len(masks)):
            h = Counter()
            for y, z in itertools.combinations([t for t in range(len(masks)) if t != x], 2):
                h[bin(masks[x] & masks[y] & masks[z]).count("1")] += 1
            out.append(tuple(sorted(h.items())))
        return out

    pt, bl = profile(pm), profile(bm)
    return (tuple(sorted(Counter(pt).items())), tuple(sorted(Counter(bl).items())))


def nauty_graph(blocks):
    # vertices 0..24 points, 25..49 blocks; colour classes in fixed order (points, blocks)
    adj = {p: [25 + j for j, B in enumerate(blocks) if p in B] for p in range(25)}
    return pynauty.Graph(50, directed=False, adjacency_dict=adj,
                         vertex_coloring=[set(range(25)), set(range(25, 50))])


def cert(blocks):
    return pynauty.certificate(nauty_graph(blocks))


def explicit_iso(b1, b2):
    """Point bijection D1 -> D2 from canonical labelings, verified directly; None if it fails."""
    l1 = pynauty.canon_label(nauty_graph(b1))  # l[i] = original vertex placed at canonical position i
    l2 = pynauty.canon_label(nauty_graph(b2))
    f = {l1[i]: l2[i] for i in range(50)}
    if any(not (f[p] < 25) for p in range(25)):
        return None
    img = sorted(tuple(sorted(f[p] for p in B)) for B in b1)
    return f if img == sorted(tuple(sorted(B)) for B in b2) else None


def classify(named):
    """named: list of (name, blocks). Returns (classes by nauty certificate, number of distinct invariants)."""
    bycert, invs = {}, set()
    for name, bl in named:
        bycert.setdefault(cert(bl), []).append(name)
        invs.add(invariant(bl))
    return list(bycert.values()), len(invs)


def main():
    spence_fn, cat_fn, data = sys.argv[1:4]
    sp_rows, sp_cols = parse_spence(spence_fn)
    cat = parse_catalogue(cat_fn)
    print(f"Spence: {len(sp_rows)} matrices; catalogue: {len(cat)} designs")
    assert all(is_design(B) for B in sp_rows) and all(is_design(B) for B in sp_cols) and all(is_design(B) for B in cat)
    print("all Spence matrices (rows and columns as blocks) and all catalogue lines are 2-(25,9,3) designs")

    sol = {}
    for fn in sorted(glob.glob(os.path.join(data, "sol-spence25-*.json")) + glob.glob(os.path.join(data, "sol-library25-*.json"))):
        d = json.load(open(fn))
        assert d["v"] == 25 and d.get("point_base", 0) == 0
        sol[os.path.basename(fn)] = sorted(tuple(sorted(B)) for B in d["blocks"])
    print(f"Sol inputs: {len(sol)}")
    assert len(sol) == 78
    assert all(is_design(B) for B in sol.values()), "a Sol input is not a 2-(25,9,3)"
    print("check 1 OK: all 78 Sol inputs are 2-(25,9,3) designs with b = 25")

    rows_match = cols_match = 0
    for i in range(40):
        s = sol[f"sol-spence25-{i + 1:02d}.json"]
        rows_match += s == sp_rows[i]
        cols_match += s == sp_cols[i]
    print(f"check 2: sol-spence25-NN equals Spence matrix NN with rows as blocks: {rows_match}/40; with columns: {cols_match}/40")
    assert rows_match == 40 or cols_match == 40

    lib = [n for n in sol if n.startswith("sol-library25-")]
    ok = sum(sol[n] == cat[int(n[14:16]) - 1] for n in lib)
    print(f"check 3: sol-library25-NN equals catalogue line NN: {ok}/{len(lib)}")
    assert ok == len(lib) == 38

    classes, ninv = classify(list(sol.items()))
    print(f"check 4: Sol inputs: {len(classes)} nauty isomorphism classes; my invariant alone separates {ninv} classes")
    assert len(classes) == 78

    cclasses, ninv = classify([(f"cat{i + 1:02d}", B) for i, B in enumerate(cat)])
    print(f"check 5a: catalogue: {len(cclasses)} nauty isomorphism classes; my invariant alone separates {ninv}")
    assert len(cclasses) == 78

    # every Spence design (rows as blocks) is isomorphic to exactly one catalogue design; the 40 hit 40 distinct lines
    catcert = {cert(B): j for j, B in enumerate(cat)}
    hit = {}
    for i, B in enumerate(sp_rows):
        j = catcert[cert(B)]
        assert explicit_iso(B, cat[j]) is not None, f"Spence {i + 1}: explicit isomorphism check failed"
        hit[i + 1] = j + 1
    lines = sorted(hit.values())
    print(f"check 5b: Spence 1..40 map to {len(set(lines))} distinct catalogue lines: {lines}")
    lib_lines = sorted(int(n[14:16]) for n in lib)
    print(f"  Sol's 38 library lines: {lib_lines}")
    dual = sum(cert(B) in catcert for B in sp_cols)
    print(f"  Spence with columns as blocks: {dual}/40 also in the catalogue (duals)")
    print(f"  union covers all 78 lines: {sorted(set(lines) | set(lib_lines)) == list(range(1, 79))}, overlap: {sorted(set(lines) & set(lib_lines))}")
    json.dump({"spence_to_catalogue_line": hit}, open(os.path.join(data, "claude_spence_catalogue_map.json"), "w"))


if __name__ == "__main__":
    main()
