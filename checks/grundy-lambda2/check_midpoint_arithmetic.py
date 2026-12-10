# Exact check of the arithmetic in DESIGNS.md Theorem 10, steps 1-4 (symmetric-v2 Steps 5-7) for every integral symmetric (v,k,lam), lam>=2, 2*lam<k, v<=VMAX
from fractions import Fraction as F
from math import ceil
VMAX=20000
bad=[];cnt=0;midcov=[]
def cdiv(a,b): return -((-a)//b)
for lam in range(2,(VMAX-3)//4+1):   # k > 2*lam forces v = 1+k(k-1)/lam >= 4*lam+3
    for k in range(2*lam+1, 10**6):
        if (k*(k-1))%lam: continue
        v=1+k*(k-1)//lam
        if v>VMAX: break
        if lam==2 and k%2==1: continue   # prime criterion
        x=F(k,lam); rho=x-1
        dstar = (ceil(x)-1) if lam>=3 else int(x)
        t=dstar+1
        # exact lower bound on d(s): ceil(k^2 s/(k+lam(s-1)))
        def d(s): return cdiv(k*k*s, k+lam*(s-1)) if s>0 else 0
        L=v+1
        for j in {L//2, L-L//2}:
            # Step 5: for m,n>=t, m+n=j : (d(m)-m)+(d(n)-n) >= v
            for m in range(t, j-t+1):
                n=j-m
                if (d(m)-m)+(d(n)-n) < v: bad.append(('step5',v,k,lam,j,m,n)); break
        # Step 6: majority sizes >= half - dstar ; rectangle: s points, u blocks no incidences => u <= v - d(s)
        for j in (L//2,):
            s=j-dstar; u=(L-j)-dstar
            if u <= v-d(s) or s <= v-d(u): bad.append(('step6',v,k,lam,s,u))
        # pivot position: block pivot is at least the (ceil(k/lam)+1)-st block; need > dstar
        if not (ceil(x)+1 > dstar): bad.append(('pivot',v,k,lam))
        cnt+=1
        if lam>=3 and 2*dstar<=lam: midcov.append((v,k,lam))
        assert (lam>=3 and 2*dstar<=lam) == (lam>=3 and k<=lam*(lam//2+1)), (v,k,lam)
print('parameter sets checked:',cnt,' failures:',bad[:10], len(bad))
print('midpoint-range sets (v<=%d), first 15:'%VMAX, midcov[:15])
