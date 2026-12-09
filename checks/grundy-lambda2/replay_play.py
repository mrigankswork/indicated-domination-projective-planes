#!/usr/bin/env python3
"""Trivial replay checker for a legal play (closed-neighbourhood sequence) in H(D).

Written by Claude from the STATEMENT.md definitions only. Deliberately naive.

Input JSON: {"v": int, "blocks": [[points...], ...], "play": ["p3", "B0", ...]}
  points are 0..v-1; "pX" is point X, "BX" is the block with index X in "blocks"
  (repeated blocks are separate indices).
Checks: every vertex exists, no vertex repeats, and each N[y_i] contains a vertex
outside N[y_1] u ... u N[y_{i-1}]. Prints the play length and exits 0 if legal, 1 if not.
"""
import json
import sys


def closed_nbhd(v, blocks, y):
    kind, idx = y[0], int(y[1:])
    if kind == "p":
        assert 0 <= idx < v, f"no point {idx}"
        return {y} | {f"B{j}" for j, B in enumerate(blocks) if idx in B}
    if kind == "B":
        assert 0 <= idx < len(blocks), f"no block {idx}"
        return {y} | {f"p{x}" for x in blocks[idx]}
    raise ValueError(f"bad vertex name {y!r}")


def replay(v, blocks, play):
    assert len(set(play)) == len(play), "a vertex repeats"
    dominated = set()
    for i, y in enumerate(play, 1):
        new = closed_nbhd(v, blocks, y) - dominated
        if not new:
            return False, f"move {i} ({y}) dominates nothing new"
        dominated |= new
    return True, f"legal play of length {len(play)}; dominated {len(dominated)} of {v + len(blocks)} vertices"


def main():
    data = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else json.load(sys.stdin)
    ok, msg = replay(data["v"], [set(B) for B in data["blocks"]], data["play"])
    print(("OK: " if ok else "ILLEGAL: ") + msg)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
