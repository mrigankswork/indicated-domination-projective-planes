# q = 3: independent exhaustive value of the game on H_3 (2^26 dominated sets), different code path from dp.c: memoised alpha-beta-free AND-OR on "can Dominator finish in <= k more moves", plain Python, adjacency from a difference set {0,1,3,9} mod 13.
import sys, functools
sys.setrecursionlimit(10000); v=13; D=[0,1,3,9]
assert sorted((a-b)%13 for a in D for b in D if a!=b)==list(range(1,13))
N=[0]*26
for l in range(13):
    for d in D: p=(l+d)%13; N[p]|=1<<(13+l); N[13+l]|=1<<p
for x in range(26): N[x]|=1<<x
FULL=(1<<26)-1; nb=[[y for y in range(26) if N[x]>>y&1] for x in range(26)]
memo={}
def win(dom,k):              # Dominator can finish in at most k further moves
    if dom==FULL: return True
    m=bin(FULL^dom).count('1')
    if k<=0: return False
    if m<=k: return True      # each move dominates at least one new vertex
    key=(dom,k)
    if key in memo: return memo[key]
    r=False; und=FULL^dom
    zs=[z for z in range(26) if und>>z&1]
    zs.sort(key=lambda z:-min(bin(N[y]&und).count('1') for y in nb[z]))
    for z in zs:
        if all(win(dom|N[y],k-1) for y in sorted(nb[z],key=lambda y:bin(N[y]&und).count('1'))): r=True; break
    memo[key]=r; return r
print('<= 13:',win(0,13),'states',len(memo)); memo.clear()
