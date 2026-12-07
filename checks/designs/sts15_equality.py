import json, itertools, sys, os
P=1000003
S=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"data","sts15.json")))
def rank(vecs):
    rows=[list(v) for v in vecs]; r=0; n=len(rows[0]) if rows else 0
    for c in range(n):
        piv=next((i for i in range(r,len(rows)) if rows[i][c]%P),None)
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]; inv=pow(rows[r][c],P-2,P)
        rows[r]=[x*inv%P for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]%P:
                f=rows[i][c]; rows[i]=[(a-f*b)%P for a,b in zip(rows[i],rows[r])]
        r+=1
    return r
def packing(v,T):
    def go(av,ch):
        if len(ch)==4: return ch
        x=min(av)
        for t in T:
            if x in t and set(t)<=av:
                res=go(av-set(t),ch+[t])
                if res: return res
        return go(av-{x},ch) if len(av)-1>=3*(4-len(ch)) else None
    return go(frozenset(range(v)),[])
bad_total=0
for key in ["15,%d"%i for i in (14,16,24,26,29,35,40,52,59,62)]:
    T=[tuple(t) for t in S[key]]; v=15; b=len(T); lam=1
    C=packing(v,T); Ci=[T.index(c) for c in C]; unc=sorted(set(range(v))-set().union(*map(set,C)))
    blocks_of=[[j for j,t in enumerate(T) if p in t] for p in range(v)]
    def w(x):  # x=('p',i) or ('b',j)
        vec=[0]*(b+1)
        if x[0]=='p':
            for j in blocks_of[x[1]]: vec[j]=1
            vec[b]=-lam%P
        else: vec[x[1]]=1
        return vec
    def u(x):
        vec=[0]*(b+1)
        if x[0]=='p':
            for j in blocks_of[x[1]]: vec[j]=1
            vec[b]=1
        else: vec[x[1]]=1
        return vec
    z=[0]*(b+1)
    for j in Ci: z[j]=1
    z[b]=-1%P
    def N(x):
        return {('b',j) for j in blocks_of[x[1]]}|{x} if x[0]=='p' else {('p',p) for p in T[x[1]]}|{x}
    allv={('p',i) for i in range(v)}|{('b',j) for j in range(b)}
    cnt=[0,0]
    def phase2(sel,dom,k):


        if k==len(unc):
            cnt[0]+=1; d=len(sel)
            vecs=[w(y) for y in sel]+[z]
            und=allv-dom
            ann=all(sum(a*c for a,c in zip(u(x),vv))%P==0 for x in und for vv in vecs)
            if not ann or rank(vecs)!=d+1: cnt[1]+=1
            return
        x=('p',unc[k])
        if x in dom: phase2(sel,dom,k+1); return
        for y in N(x):
            phase2(sel+[y],dom|N(y),k+1)
    def phase1(sel,dom,i):
        if i==4: phase2(sel,dom,0); return
        x=('b',Ci[i]); assert x not in dom
        for y in N(x): phase1(sel+[y],dom|N(y),i+1)
    phase1([],set(),0)
    print(key,"packing",C,"uncovered",unc,"openings",cnt[0],"failures",cnt[1]); bad_total+=cnt[1]
print("TOTAL FAILURES",bad_total)
import sys
sys.exit(1 if bad_total else 0)
