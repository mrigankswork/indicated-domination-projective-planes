# Every projective plane of order 3 is isomorphic to the plane {l, l+1, l+3, l+9} mod 13 used in check_q3.py.
# Normal form (no loss of generality): name a point 0, its four lines {0,1,2,3}, {0,4,5,6}, {0,7,8,9}, {0,10,11,12}
# (groups G1..G4 of three points each). The point 1 lies on three more lines; such a line meets each of the lines through 0
# other than {0,1,2,3} in one point other than 0, and two of them cannot share a second point, so they are a bijection onto
# G2, G3, G4; rename inside G2, G3, G4 so that they are {1,4,7,10}, {1,5,8,11}, {1,6,9,12}. The other six lines miss 0 and 1,
# so each consists of 2 or 3 and one point of each of G2, G3, G4. The search below finds every way to choose these six lines
# so that every pair of points is on exactly one line, and maps each solution onto the Singer plane by an explicit bijection
# that is then checked line by line. Exact, exhaustive, no symmetry beyond the normal form.
import itertools
fixed=[{0,1,2,3},{0,4,5,6},{0,7,8,9},{0,10,11,12},{1,4,7,10},{1,5,8,11},{1,6,9,12}]
cand=[{g,a,b,c} for g in (2,3) for a in (4,5,6) for b in (7,8,9) for c in (10,11,12)]
pairs=lambda l:{frozenset(p) for p in itertools.combinations(sorted(l),2)}
allpairs={frozenset(p) for p in itertools.combinations(range(13),2)}
sols=[]
def search(lines,covered):
    if covered==allpairs: sols.append([frozenset(l) for l in lines]); return
    need=min(allpairs-covered,key=sorted)
    for l in cand:
        if need<=l and not (pairs(l)&covered): search(lines+[l],covered|pairs(l))
cov=set()
for l in fixed: assert not (pairs(l)&cov); cov|=pairs(l)
search(fixed,cov)
def isplane(L):
    return len(L)==13 and all(len(l)==4 for l in L) and all(len(a&b)==1 for a,b in itertools.combinations(L,2)) \
        and all(sum(1 for l in L if {x,y}<=l)==1 for x,y in itertools.combinations(range(13),2))
singer=[frozenset((l+d)%13 for d in (0,1,3,9)) for l in range(13)]
assert isplane(singer)
def iso(A,B):
    # bijection f of points with f(line of A) a line of B for every line; backtracking, collinear triples preserved
    LB=set(B); colA={frozenset(t) for l in A for t in itertools.combinations(l,3)}; colB={frozenset(t) for l in B for t in itertools.combinations(l,3)}
    f={}
    def ext(i):
        if i==13: return all(frozenset(f[x] for x in l) in LB for l in A)
        for y in range(13):
            if y in f.values(): continue
            ok=all((frozenset((i,a,b)) in colA)==(frozenset((y,f[a],f[b])) in colB) for a,b in itertools.combinations(range(i),2))
            if ok:
                f[i]=y
                if ext(i+1): return True
                del f[i]
        return False
    return dict(f) if ext(0) else None
assert sols, "no plane found"
for L in sols:
    assert isplane(L)
    f=iso(L,singer); assert f is not None and sorted(f.values())==list(range(13))
    assert {frozenset(f[x] for x in l) for l in L}==set(singer)
print('OK: %d planes of order 3 in normal form, each mapped onto the Singer plane by an explicit isomorphism' % len(sols))
