#!/usr/bin/env python3
"""Download the 78 triplanes 2-(25,9,3) from their two public sources, check SHA-256, write JSON inputs.

  python3 fetch_triplanes.py [outdir]      (default: data/)

Sources (both downloaded and hashed on 9 December 2026):
  Spence's 40 symmetric 2-(25,9,3) designs with nontrivial automorphism group
    https://www.maths.gla.ac.uk/~es/symmdes/25-9-3
    SHA-256 7aad42e6e426432492d8c9013093c064e9ea73c1b63cd9cf8f461302ea2ab5e0
  All 78 classes: Heinlein, Ivanov, McKay, Östergård, "A library of combinatorial 2-designs", Zenodo,
    doi:10.5281/zenodo.8262680 (record 8262681), file 25_9_3.gz
    https://zenodo.org/records/8262681/files/25_9_3.gz?download=1
    SHA-256 99f15248bd12bf7212d68d1cddb31478e8081391c27f7157f095ece4697779ba

Output (0-based points, blocks in source order; names as used in results/):
  sol-spence25-NN.json   Spence matrix NN (rows read as blocks), NN = 01..40
  sol-library25-NN.json  library line NN, for the 38 lines not isomorphic to any Spence design
                         (the line numbers below; verify_triplanes.py re-derives this split with nauty)
"""
import gzip
import hashlib
import json
import os
import re
import sys
import urllib.request

SPENCE_URL = "https://www.maths.gla.ac.uk/~es/symmdes/25-9-3"
SPENCE_SHA = "7aad42e6e426432492d8c9013093c064e9ea73c1b63cd9cf8f461302ea2ab5e0"
LIB_URL = "https://zenodo.org/records/8262681/files/25_9_3.gz?download=1"
LIB_SHA = "99f15248bd12bf7212d68d1cddb31478e8081391c27f7157f095ece4697779ba"
LIBRARY_ONLY_LINES = [7, 8, 9, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 27, 28, 29, 30, 33, 34, 38, 41, 43,
                      50, 54, 55, 57, 58, 59, 60, 61, 62, 63, 64, 65, 72, 73, 76]


def fetch(url, sha, path):
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "design-checks/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if h != sha:
        sys.exit(f"SHA-256 mismatch for {path}: {h} (expected {sha})")
    print(f"ok  {path}  sha256 {h}")


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "data"
    os.makedirs(out, exist_ok=True)
    sp, lib = os.path.join(out, "spence-25-9-3.txt"), os.path.join(out, "25_9_3.gz")
    fetch(SPENCE_URL, SPENCE_SHA, sp)
    fetch(LIB_URL, LIB_SHA, lib)
    rows = [ln.strip() for ln in open(sp) if re.fullmatch(r"[01]{25}", ln.strip())]
    assert len(rows) == 40 * 25
    for i in range(40):
        m = rows[25 * i:25 * i + 25]
        blocks = [[j for j, c in enumerate(r) if c == "1"] for r in m]
        json.dump({"v": 25, "point_base": 0, "blocks": blocks, "source": f"Spence 25-9-3, matrix {i + 1} (rows as blocks)"},
                  open(os.path.join(out, f"sol-spence25-{i + 1:02d}.json"), "w"))
    lines = gzip.open(lib, "rt").read().splitlines()
    assert len(lines) == 78
    for n in LIBRARY_ONLY_LINES:
        f = lines[n - 1].split()
        blocks = [[x for x in range(25) if (int(h, 16) >> x) & 1] for h in f[2:]]
        json.dump({"v": 25, "point_base": 0, "blocks": blocks, "source": f"HIMÖ library 25_9_3.gz, line {n}"},
                  open(os.path.join(out, f"sol-library25-{n:02d}.json"), "w"))
    print(f"wrote 40 Spence + {len(LIBRARY_ONLY_LINES)} library designs to {out}/")


if __name__ == "__main__":
    main()
