# q = 3: every position with t = 3, s <= 2, K = a = 0 (T a triangle, S a set of at most two points on it) is won by Dominator within 4 further moves,
# every branch ending with e < 0 or with the hypotheses of Lemma 1 or Lemma 1*. All triangles and all S are checked, no symmetry is used.
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import itertools
from check import *
g=G(pg(3),3); q=3
def done(S,T):
    R,U,Rs,W,K,a,b,e=stats(g,S,T); s,t=pc(S),pc(T)
    if e<0: return 'e'
    if s<=2 and pc(Rs)>=s and K+a>tau(q,t): return 'L1*'
    if t<=2 and pc(R)>=t and K+b>tau(q,s): return 'L1'
    return None
from functools import lru_cache
@lru_cache(None)
def win(S,T,depth):
    d=done(S,T)
    if d: return True
    R,U,Rs,W=st(g,S,T)
    if not U and not W: return pc(S)+pc(T)<=13
    if depth==0: return False
    for z in [('p',u) for u in bits(U)]+[('l',l) for l in bits(W)]:
        if all(win(S|a,T|b,depth-1) for a,b in replies(g,z)): return True
    return False
def mind(S,T):
    for d in range(0,9):
        if win(S,T,d): return d

import collections
count=collections.Counter(); n=0
for Tx in itertools.combinations(range(13),3):
    T=sum(1<<l for l in Tx)
    if Kf(g.P,T): continue
    cov=0
    for l in Tx: cov|=g.L[l]
    for s in range(3):
        for Sx in itertools.combinations(list(bits(cov)),s):
            S=sum(1<<p for p in Sx); d=mind(S,T); assert d is not None and d<=4,(S,T); count[s,d]+=1; n+=1
print('OK: %d exit positions, further moves needed (s, depth): %s'%(n,dict(sorted(count.items()))))
