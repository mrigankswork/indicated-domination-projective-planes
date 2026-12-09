#!/usr/bin/env python3
"""Claude's exhaustive decision: does H(D) have a legal play of length L (default b+1)?

Written from the STATEMENT.md / DESIGNS.md definitions only; Sol's code was not read.

State: the set U of undominated vertices (a legal move is any y with N[y] & U != 0, and it
turns U into U minus N[y]; a played vertex has empty footprint afterwards, so U is the whole state).
search(U, t) = "at least t more legal moves are possible from U".

Pruning, both sound:
 * Rank bound (DESIGNS.md Lemma 2 + the Theorem 3 vectors). Over a field F, put
   u_p = (a_p, 1), w_p = (a_p, -lambda) for points, u_B = w_B = (e_B, 0) for blocks.
   Then u_x . w_y != 0 exactly when x in N[y], provided r - lambda != 0 in F (points: p != q gives
   lambda - lambda = 0; p = q gives r - lambda). From U, every continuation has at most
   dim span{u_x : x in U} moves. Used over F_p for primes p not dividing r - lambda; the minimum
   over the primes is still a valid bound. Here dim = |U & blocks| + rank of the point rows of U
   restricted to the coordinates of blocks not in U plus the last coordinate.
 * Failure memo: if t moves are impossible from U, so are t' >= t moves.
Moves with the same footprint N[y] & U lead to the same state, so only one is tried.
No other pruning (in particular no move-ordering assumption). A YES returns the play, which is
replayed by checks/replay_play.py.

Usage: python3 -I checks/claude_rank_search.py [--engine py|c] [--cap seconds (c only; child killed at the cap)] [--min] [--sing]  (c only: inclusion-minimal footprints; singleton-footprint rule) [--L n] [--primes 3,5] design.json ...
(--engine c uses checks/claude_rank_search.c, same algorithm; build: cc -O2 -o checks/claude_rank_search checks/claude_rank_search.c)
"""
import itertools
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.setrecursionlimit(10000)


def load(fn):
    d = json.load(open(fn))
    v, blocks = d["v"], [list(B) for B in d["blocks"]]
    pts = {x for B in blocks for x in B}
    base = d.get("point_base")
    if base is None:
        base = 0 if pts <= set(range(v)) else 1
    blocks = [[x - base for x in B] for B in blocks]
    assert {x for B in blocks for x in B} <= set(range(v))
    return v, blocks


def params(v, blocks):
    k = len(blocks[0])
    assert all(len(set(B)) == len(B) == k for B in blocks)
    cnt = {e: 0 for e in itertools.combinations(range(v), 2)}
    for B in blocks:
        for e in itertools.combinations(sorted(B), 2):
            cnt[e] += 1
    lams = set(cnt.values())
    assert len(lams) == 1, "not a 2-design"
    lam = lams.pop()
    r = sum(1 for B in blocks if 0 in B)
    assert all(sum(1 for B in blocks if p in B) == r for p in range(v))
    assert 2 <= k < v
    return k, lam, r


def rank_mod_p(rows, p):
    """rows: list of lists of ints; rank over F_p."""
    rows = [[x % p for x in r] for r in rows]
    rank, ncol = 0, len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rank, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][c], p - 2, p)
        pr = [(x * inv) % p for x in rows[rank]]
        rows[rank] = pr
        for i in range(len(rows)):
            if i != rank and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], pr)]
        rank += 1
        if rank == len(rows):
            break
    return rank


def decide(v, blocks, L, primes):
    b = len(blocks)
    n = v + b
    nb = []
    for p in range(v):
        m = 1 << p
        for j, B in enumerate(blocks):
            if p in B:
                m |= 1 << (v + j)
        nb.append(m)
    for j, B in enumerate(blocks):
        m = 1 << (v + j)
        for p in B:
            m |= 1 << p
        nb.append(m)
    inc = [[1 if p in B else 0 for B in blocks] for p in range(v)]
    PMASK = (1 << v) - 1
    fail = {}
    stats = {"nodes": 0, "rank_prunes": 0}
    rank_cache = {}

    def bound(U):
        if U in rank_cache:
            return rank_cache[U]
        ub = [j for j in range(b) if (U >> (v + j)) & 1]
        up = [p for p in range(v) if (U >> p) & 1]
        nb_blocks = len(ub)
        if not up:
            val = nb_blocks
        else:
            ubs = set(ub)
            cols = [j for j in range(b) if j not in ubs]
            rows = [[inc[p][j] for j in cols] + [1] for p in up]
            val = nb_blocks + min(rank_mod_p(rows, q) for q in primes)
        rank_cache[U] = val
        return val

    path = []

    def search(U, t):
        if t <= 0:
            return True
        stats["nodes"] += 1
        if fail.get(U, 1 << 30) <= t:
            return False
        if bound(U) < t:
            stats["rank_prunes"] += 1
            fail[U] = t
            return False
        seen = set()
        for y in range(n):
            F = nb[y] & U
            if F and F not in seen:
                seen.add(F)
                path.append(y)
                if search(U & ~nb[y], t - 1):
                    return True
                path.pop()
        fail[U] = min(fail.get(U, 1 << 30), t)
        return False

    full = (1 << n) - 1
    ok = search(full, L)
    play = [f"p{y}" if y < v else f"B{y - v}" for y in path] if ok else None
    return ok, play, stats, len(fail)


def main():
    args = sys.argv[1:]
    L = None
    primes = None
    engine = "py"
    cap = None
    if "--cap" in args:
        i = args.index("--cap"); cap = float(args[i + 1]); del args[i:i + 2]
    use_min = use_sing = 0
    if "--min" in args:
        use_min = 1; args.remove("--min")
    if "--sing" in args:
        use_sing = 1; args.remove("--sing")
    if "--engine" in args:
        i = args.index("--engine"); engine = args[i + 1]; del args[i:i + 2]
    if "--L" in args:
        i = args.index("--L"); L = int(args[i + 1]); del args[i:i + 2]
    if "--primes" in args:
        i = args.index("--primes"); primes = [int(x) for x in args[i + 1].split(",")]; del args[i:i + 2]
    for fn in args:
        v, blocks = load(fn)
        k, lam, r = params(v, blocks)
        b = len(blocks)
        target = b + 1 if L is None else L
        ps = primes or [q for q in (3, 5, 7, 11, 13) if (r - lam) % q][:2]
        assert all((r - lam) % q for q in ps), "a prime divides r - lambda: bound not valid"
        t0 = time.time()
        if engine == "c":
            inp = f"{v} {b} {target} {len(ps)} {' '.join(map(str, ps))} {use_min} {use_sing}\n" + "".join(
                f"{len(B)} {' '.join(map(str, B))}\n" for B in blocks)
            try:
                res = subprocess.run([os.path.join(HERE, "claude_rank_search")], input=inp, capture_output=True,
                                     text=True, timeout=cap)  # on timeout the child is killed
            except subprocess.TimeoutExpired:
                print(f"{os.path.basename(fn)}: no-rules run TIMEOUT ({cap / 3600:g} h)" if cap >= 3600 else
                      f"{os.path.basename(fn)}: no-rules run TIMEOUT ({cap:g} s)", flush=True)
                continue
            assert res.returncode == 0, res.stderr
            out = res.stdout.split()
            ok = out[0] == "YES"
            play = [f"p{int(y)}" if int(y) < v else f"B{int(y) - v}" for y in out[1:]] if ok else None
            info = "" if ok else " ".join(out[1:])
        else:
            ok, play, stats, memo = decide(v, blocks, target, ps)
            info = f"nodes={stats['nodes']} rank_prunes={stats['rank_prunes']} memo={memo}"
        dt = time.time() - t0
        line = (f"{os.path.basename(fn)}: 2-({v},{k},{lam}) b={b} r={r} L={target} primes={ps} engine={engine}{'+min' if use_min else ''}{'+sing' if use_sing else ''} "
                f"{'YES' if ok else 'NO'} {info} {dt:.1f}s")
        if ok:
            cert = {"v": v, "blocks": blocks, "play": play}
            rr = subprocess.run([sys.executable, "-I", os.path.join(HERE, "replay_play.py")], input=json.dumps(cert),
                                capture_output=True, text=True)
            line += " | play: " + " ".join(play) + " | replay: " + rr.stdout.strip()
        print(line, flush=True)


if __name__ == "__main__":
    main()
