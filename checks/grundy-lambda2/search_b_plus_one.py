#!/usr/bin/env python3
"""Decide whether the incidence graph of a 2-design has a legal play of length b+1."""

import argparse
import json
from collections import Counter
from itertools import combinations
from pathlib import Path


def load_design(path):
    design = json.loads(path.read_text())
    v, blocks = design["v"], design["blocks"]
    point_base = design.get("point_base", 1)
    if type(point_base) is not int or point_base not in (0, 1):
        raise ValueError("point_base must be 0 or 1")
    lam = validate_design(v, blocks, point_base)
    if point_base == 0:
        blocks = [[point + 1 for point in block] for block in blocks]
    return v, blocks, lam


def validate_design(v, blocks, point_base):
    if type(v) is not int or v < 3 or not blocks:
        raise ValueError("expected at least three points and a nonempty block list")
    k = len(blocks[0])
    if not 2 <= k < v:
        raise ValueError("block size must satisfy 2 <= k < v")

    pair_counts = Counter()
    for block in blocks:
        if any(type(point) is not int or not point_base <= point < point_base + v for point in block):
            raise ValueError(f"block points must lie in the design's {v} point labels")
        if len(block) != k or len(set(block)) != k:
            raise ValueError("each block must contain k distinct points")
        pair_counts.update(combinations(sorted(block), 2))

    multiplicities = set(pair_counts.values())
    if len(pair_counts) != v * (v - 1) // 2 or len(multiplicities) != 1:
        raise ValueError("each point pair must lie in the same positive number of blocks")
    return multiplicities.pop()


def incidence_neighborhoods(v, blocks):
    # Internal indices 0..v-1 are points. Each block row has its own vertex.
    neighborhoods = [1 << vertex for vertex in range(v + len(blocks))]
    for block_vertex, block in enumerate(blocks, start=v):
        for point in block:
            point_vertex = point - 1
            neighborhoods[point_vertex] |= 1 << block_vertex
            neighborhoods[block_vertex] |= 1 << point_vertex
    return neighborhoods


def find_play(neighborhoods, target, memo_limit=1_000_000):
    """Return a list of vertex indices or None, plus the number of expanded states."""
    n = len(neighborhoods)
    play = []
    failed = {}  # Uncovered mask -> smallest number of moves proved impossible.
    expanded = 0

    def search(uncovered, moves_left):
        nonlocal expanded
        if moves_left == 0:
            return True
        surplus = uncovered.bit_count() - moves_left
        if surplus < 0 or failed.get(uncovered, n + 1) <= moves_left:
            return False

        expanded += 1
        options = {}
        for vertex, neighbors in enumerate(neighborhoods):
            footprint = neighbors & uncovered
            size = footprint.bit_count()
            if size == 1:
                # Playing this move first can invalidate at most one move of a suffix.
                options = {footprint: vertex}
                break
            if 2 <= size <= surplus + 1:
                options.setdefault(footprint, vertex)

        for footprint in sorted(options, key=int.bit_count):
            play.append(options[footprint])
            if search(uncovered ^ footprint, moves_left - 1):
                return True
            play.pop()

        if len(failed) >= memo_limit:
            failed.clear()  # The cache only avoids repeated work.
        failed[uncovered] = moves_left
        return False

    found = search((1 << n) - 1, target)
    return play if found else None, expanded


def solve(path):
    v, blocks, lam = load_design(path)
    b = len(blocks)
    play, expanded = find_play(incidence_neighborhoods(v, blocks), b + 1)
    labels = [f"P{point}" for point in range(1, v + 1)]
    labels.extend(f"B{block}" for block in range(1, b + 1))
    return {
        "design": path.stem,
        "v": v,
        "k": len(blocks[0]),
        "lambda": lam,
        "b": b,
        "target": b + 1,
        "answer": "YES" if play is not None else "NO",
        "play": None if play is None else [labels[vertex] for vertex in play],
        "expanded_states": expanded,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("designs", type=Path, nargs="+", help="JSON files with v and blocks")
    args = parser.parse_args()
    for path in args.designs:
        try:
            result = solve(path)
        except (OSError, ValueError, TypeError, KeyError) as error:
            parser.error(f"{path}: {error}")
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
