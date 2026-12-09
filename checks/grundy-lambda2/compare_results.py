#!/usr/bin/env python3
"""Compare the two searches design by design; print disagreements first.

  python3 compare_results.py CLAUDE_LOG SOL_JSONL [SOL_JSONL ...]

CLAUDE_LOG: output lines of claude_rank_search.py ("<name>.json: 2-(v,k,λ) b=.. r=.. L=.. ... YES|NO ...").
SOL_JSONL : output of search_b_plus_one.py / run_triplanes.py (one JSON object per design; "design", "v", "k",
            "lambda", "b", "target", "answer").
Only designs present in the Sol files are compared; a design missing from the Claude log is reported.
"""
import json
import re
import sys


def main():
    log, sol_files = sys.argv[1], sys.argv[2:]
    mine = {}
    for ln in open(log):
        m = re.match(r"(\S+)\.json: 2-\((\d+),(\d+),(\d+)\) b=(\d+) r=(\d+) L=(\d+) .*? (YES|NO)\b", ln)
        if m:
            name, v, k, lam, b, r, L, ans = m.groups()
            mine[name] = dict(v=int(v), k=int(k), lam=int(lam), b=int(b), L=int(L), ans=ans)
    sol = {}
    for fn in sol_files:
        for ln in open(fn):
            if ln.strip():
                d = json.loads(ln)
                sol[d["design"]] = d
    missing = [n for n in sol if n not in mine]
    dis = []
    for n, s in sol.items():
        a = mine.get(n)
        if a and (a["ans"] != s["answer"] or a["L"] != s["target"] or a["b"] != s["b"] or a["v"] != s["v"]
                  or a["k"] != s["k"] or a["lam"] != s["lambda"]):
            dis.append((n, a, s))
    print(f"designs in Sol files: {len(sol)}; in Claude log: {len(mine)}; missing from Claude log: {missing}")
    print(f"DISAGREEMENTS: {len(dis)}")
    for n, a, s in dis:
        print("  ", n, "Claude:", a, "Sol:", {k: s[k] for k in ("v", "k", "lambda", "b", "target", "answer")})
    agree = [n for n in sol if n in mine and n not in {d[0] for d in dis}]
    print(f"agreeing: {len(agree)} (answers: {sorted({sol[n]['answer'] for n in agree})})")
    sys.exit(1 if dis or missing else 0)


if __name__ == "__main__":
    main()
