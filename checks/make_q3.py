# builds a winning-strategy certificate for Dominator on H_3 (total <= 13 moves) and reports facts about q = 3
import json,sys; sys.setrecursionlimit(10000)
D=[0,1,3,9]; N=[0]*26
for l in range(13):
    for d in D: p=(l+d)%13; N[p]|=1<<(13+l); N[13+l]|=1<<p
for x in range(26): N[x]|=1<<x
FULL=(1<<26)-1; nb=[[y for y in range(26) if N[x]>>y&1] for x in range(26)]; pc=lambda x:bin(x).count('1')
memo={}
def win(dom,k):
    m=26-pc(dom)
    if m<=k: return True
    if k<=0: return False
    key=(dom,k)
    if key in memo: return memo[key] is not None
    best=None; und=FULL^dom
    for z in sorted((z for z in range(26) if und>>z&1),key=lambda z:-min(pc(N[y]&und) for y in nb[z])):
        if all(win(dom|N[y],k-1) for y in sorted(nb[z],key=lambda y:pc(N[y]&und))): best=z; break
    memo[key]=best; return best is not None
assert win(0,13) and not win(0,12); memo.clear(); win(0,13)
cert={}
def walk(dom,k):
    if 26-pc(dom)<=k: return
    key='%d:%d'%(dom,k)
    if key in cert: return
    z=memo[(dom,k)]; cert[key]=z
    for y in nb[z]: walk(dom|N[y],k-1)
walk(0,13); json.dump({'plane':'lines {l, l+1, l+3, l+9} mod 13; vertices 0-12 points, 13-25 lines','moves':13,'strategy':cert},open('q3_certificate.json','w'),indent=0); print('positions in certificate',len(cert))
