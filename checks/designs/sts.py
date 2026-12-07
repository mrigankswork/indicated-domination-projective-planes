import os, urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
T=os.path.join(HERE,"data","steiner.tbl")
if not os.path.exists(T): urllib.request.urlretrieve("https://raw.githubusercontent.com/gap-packages/loops/master/data/steiner.tbl",T)
_s=open(T).read(); import re as _re; open(T,"w").write(_re.sub(r"#(16),(\d+):[ ]*\n",r"#\1,\2\n",_s))
import re, itertools, json
txt=open(os.path.join(HERE,"data","steiner.tbl")).read()
entries=re.findall(r'#(\d+),(\d+)\s*\[\s*"(\w+)",\s*"(\w+)",\s*"(\w+)"\s*\]',txt)
S={}
for order,idx,a,b,c in entries:
    v=int(order)-1
    T=[tuple(sorted(int(ch,36) for ch in t)) for t in zip(a,b,c)]
    # verify STS
    pairs=[p for t in T for p in itertools.combinations(t,2)]
    assert len(pairs)==len(set(pairs))==v*(v-1)//2, (order,idx)
    S[(v,int(idx))]=T
print({v:sum(1 for k in S if k[0]==v) for v in (13,15)})
def maxpack(v,T):
    best=[0]
    def go(av,cnt):
        if cnt+len(av)//3<=best[0]: return
        best[0]=max(best[0],cnt)
        if not av: return
        x=min(av)
        for t in T:
            if x in t and set(t)<=av: go(av-set(t),cnt+1)
        go(av-{x},cnt)
    go(frozenset(range(v)),0); return best[0]
res={}
for (v,i),T in sorted(S.items()):
    if v in (13,15):
        m=maxpack(v,T); h=v-3*m; r=(v-1)//2
        res[(v,i)]=(m,h,r)
for v in (13,15):
    from collections import Counter
    print(v, Counter((m,h) for (vv,i),(m,h,r) in res.items() if vv==v))
print("STS(15) without parallel class:", [i for (v,i),(m,h,r) in res.items() if v==15 and m<5])
json.dump({f"{v},{i}":T for (v,i),T in S.items() if v==15},open(os.path.join(HERE,"data","sts15.json"),"w"))
