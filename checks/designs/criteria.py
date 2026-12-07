import itertools, math, sys, os
def load(f):
    t=open(f).read().split(); v,b=int(t[0]),int(t[1]); i=2; B=[]
    for _ in range(b):
        k=int(t[i]); B.append(frozenset(map(int,t[i+1:i+1+k]))); i+=1+k
    return v,B
def primes(n): return [p for p in range(2,n+1) if n%p==0 and all(p%q for q in range(2,p))]
for f in "k3_edges triples4 k4_edges quads5 k5_edges triples5 k6_edges d6_3_2 triples6 fano fano_complement two_fanos fano_twice ag3_2_planes ag2_3 biplane11 biplane11_complement pg2_3".split():
    v,B=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),"data",f+".txt")); k=len(B[0]); lam=sum(1 for X in B if {0,1}<=X); r=sum(1 for X in B if 0 in X)
    # criterion 3
    c3=[p for p in primes(lam) if r%p]
    # criterion 1: some packing (m disjoint blocks, h uncovered) with r > 1+lam(m+h-1)
    c1=False
    for m in range(1,v//k+1):
        h=v-k*m
        if r>1+lam*(m+h-1) and any(len(frozenset().union(*S))==k*m for S in itertools.combinations(set(B),m)): c1=True;break
    print(f"{f:12s} v={v} k={k} lam={lam} r={r} b={len(B)}  crit1={c1}  crit3_primes={c3}")
