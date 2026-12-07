import json, itertools, os
Bs=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"data","biplanes16.json")))
def analyse(B):
    v=16; flags=[(p,j) for j,b in enumerate(B) for p in b]; F={f:i for i,f in enumerate(flags)}; nf=len(flags)
    rects=[]
    for p,q in itertools.combinations(range(v),2):
        a,b=[j for j,bl in enumerate(B) if p in bl and q in bl]; rects.append((p,q,a,b))
    # ---- component structure of products c_f (c_{pa}=c_{qb}, c_{pb}=c_{qa}) ----
    par=list(range(nf))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for p,q,a,b in rects:
        for f,g in (((p,a),(q,b)),((p,b),(q,a))): par[find(F[f])]=find(F[g])
    comps=sorted({find(i) for i in range(nf)}); cid={c:k for k,c in enumerate(comps)}
    perpoint=[tuple(sum(1 for j,bl in enumerate(B) if p in bl and cid[find(F[(p,j)])]==k) for k in range(len(comps))) for p in range(v)]
    char2 = all(all(n%2==0 for n in t) for t in perpoint)
    # ---- multiplicative system in X_f, Y_f (log form), RHS = -1 ----
    # XY^T=I off-diag: x_pa y_qa + x_pb y_qb = 0  -> X_pa+Y_qa-X_pb-Y_qb = 1/2   (and p<->q)
    # Y^TX=I off-diag: y_pa x_pb + y_qa x_qb = 0  -> Y_pa+X_pb-Y_qa-X_qb = 1/2   (and a<->b)
    rows=[]
    def X(f): return F[f]
    def Y(f): return nf+F[f]
    for p,q,a,b in rects:
        for (s,t) in ((p,q),(q,p)):
            r=[0]*(2*nf); r[X((s,a))]+=1; r[Y((t,a))]+=1; r[X((s,b))]-=1; r[Y((t,b))]-=1; rows.append(r)
        for (c,d) in ((a,b),(b,a)):
            r=[0]*(2*nf); r[Y((p,c))]+=1; r[X((p,d))]+=1; r[Y((q,c))]-=1; r[X((q,d))]-=1; rows.append(r)
    # integer left kernel via unimodular row reduction; look for u with uM=0 and odd sum
    n=len(rows); A=[r[:]+[1 if i==k else 0 for k in range(n)] for i,r in enumerate(rows)]
    m=2*nf; r0=0
    for c in range(m):
        while True:
            nz=[i for i in range(r0,n) if A[i][c]!=0]
            if not nz: break
            piv=min(nz,key=lambda i:abs(A[i][c])); A[r0],A[piv]=A[piv],A[r0]
            done=True
            for i in range(r0+1,n):
                if A[i][c]:
                    qt=A[i][c]//A[r0][c]
                    if qt: A[i]=[x-qt*y for x,y in zip(A[i],A[r0])]
                    if A[i][c]: done=False
            if done: r0+=1; break
    kern=[A[i][m:] for i in range(r0,n)]
    assert all(all(x==0 for x in A[i][:m]) for i in range(r0,n))
    odd=[u for u in kern if sum(u)%2]
    return len(comps), sorted(set(perpoint)), char2, len(kern), bool(odd), (odd[0] if odd else None), rows
for k,B in enumerate(Bs,1):
    nc,pp,c2,kd,odd,u,rows=analyse(B)
    if u:  # independently verify the certificate
        tot=[sum(ui*r[j] for ui,r in zip(u,rows)) for j in range(len(rows[0]))]
        assert all(t==0 for t in tot) and sum(u)%2==1
    print(f"biplane16_{k}: product-components={nc}, flags per point per component={pp}, "
          f"char-2 obstruction={c2}, odd-char obstruction (integer certificate found & rechecked)={odd}")
