#!/usr/bin/env python3
"""Run the exhaustive search in increasing order of three-move frontier size."""

import argparse
import json
from pathlib import Path
from time import perf_counter

from search_b_plus_one import incidence_neighborhoods, load_design, solve


def frontier_size(path):
    v, blocks, _ = load_design(path)
    neighborhoods = incidence_neighborhoods(v, blocks)
    n = len(neighborhoods)
    frontier = {(1 << n) - 1}
    moves_left = len(blocks) + 1
    for _ in range(3):
        successors = set()
        for uncovered in frontier:
            largest_footprint = uncovered.bit_count() - moves_left + 1
            for neighbors in neighborhoods:
                footprint = uncovered & neighbors
                if 0 < footprint.bit_count() <= largest_footprint:
                    successors.add(uncovered ^ footprint)
        frontier = successors
        moves_left -= 1
    return len(frontier)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("designs", type=Path, nargs="+")
    args = parser.parse_args()
    ranked = sorted((frontier_size(path), path) for path in args.designs)
    for width, path in ranked:
        start = perf_counter()
        result = solve(path)
        result["three_move_frontier"] = width
        result["seconds"] = round(perf_counter() - start, 3)
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
