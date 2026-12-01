# Independent check of q3_certificate.json: Dominator ends the game on the incidence graph of PG(2,3) within 13 moves. No code shared with make_q3.py.
import json, os, itertools
c = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'q3_certificate.json')))
lines = [frozenset((l + d) % 13 for d in (0, 1, 3, 9)) for l in range(13)]
assert len(set(lines)) == 13 and all(len(a & b) == 1 for a, b in itertools.combinations(lines, 2))          # two lines meet in one point
assert all(sum(p in l and r in l for l in lines) == 1 for p, r in itertools.combinations(range(13), 2))       # two points lie on one line
nbhd = {p: frozenset([p] + [13 + i for i, l in enumerate(lines) if p in l]) for p in range(13)}
nbhd.update({13 + i: frozenset([13 + i]) | l for i, l in enumerate(lines)})
assert all(len(n) == 5 for n in nbhd.values())
strategy = {tuple(map(int, k.split(':'))): z for k, z in c['strategy'].items()}
V = frozenset(range(26)); seen = {}
def check(dominated, left):                       # Dominator must finish within `left` more moves
    if len(V - dominated) <= left: return         # every move dominates at least one new vertex
    key = (sum(1 << x for x in dominated), left)
    if key in seen: return
    seen[key] = True
    z = strategy[key]                             # KeyError = incomplete certificate
    assert z not in dominated and left > 0
    for y in nbhd[z]: check(dominated | nbhd[y], left - 1)
check(frozenset(), 13)
print('OK: gamma_i <= 13 for the plane of order 3;', len(seen), 'positions used of', len(strategy))
