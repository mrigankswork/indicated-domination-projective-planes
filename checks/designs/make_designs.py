# Writes every test design used in DESIGNS.md to data/<name>.txt
# Format: "v b" then one line per block: "k p1 ... pk" (points 0..v-1). Checks the 2-design property.
import itertools, json, os
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.join(here,"data")
def emit(name,v,blocks):
    blocks=[sorted(b) for b in blocks]
    c=Counter(p for B in blocks for p in itertools.combinations(B,2))
    assert len(c)==v*(v-1)//2 and len(set(c.values()))==1 and len({len(B) for B in blocks})==1, name
    open(os.path.join(out,name+".txt"),"w").write(f"{v} {len(blocks)}\n"+"\n".join(f"{len(B)} "+" ".join(map(str,B)) for B in blocks)+"\n")
cyc=lambda v,D:[[(l+d)%v for d in D] for l in range(v)]
comp=lambda v,Bs:[sorted(set(range(v))-set(B)) for B in Bs]
emit("fano",7,cyc(7,(0,1,3)));            emit("fano_complement",7,comp(7,cyc(7,(0,1,3))))
emit("pg2_3",13,cyc(13,(0,1,3,9)));       emit("pg2_3_complement",13,comp(13,cyc(13,(0,1,3,9))))
emit("biplane11",11,cyc(11,(1,3,4,5,9))); emit("biplane11_complement",11,comp(11,cyc(11,(1,3,4,5,9))))
emit("pg3_2_planes_complement",15,comp(15,cyc(15,(0,1,2,4,5,8,10))))
def ag2(q):
    P=[(x,y) for x in range(q) for y in range(q)]; i={p:n for n,p in enumerate(P)}
    L={frozenset(i[(x,(m*x+c)%q)] for x in range(q)) for m in range(q) for c in range(q)}|{frozenset(i[(c,y)] for y in range(q)) for c in range(q)}
    return L
emit("ag2_2",4,ag2(2)); emit("ag2_3",9,ag2(3))
P3=list(itertools.product((0,1),repeat=3))
emit("ag3_2_planes",8,[S for S in itertools.combinations(range(8),4) if all(sum(P3[i][c] for i in S)%2==0 for c in range(3))])
for v in (3,4,5,6): emit(f"k{v}_edges",v,itertools.combinations(range(v),2))
emit("triples4",4,itertools.combinations(range(4),3)); emit("triples5",5,itertools.combinations(range(5),3))
emit("triples6",6,itertools.combinations(range(6),3)); emit("quads5",5,itertools.combinations(range(5),4))
emit("d6_3_2",6,[(0,1,2),(0,1,3),(0,2,4),(0,3,5),(0,4,5),(1,2,5),(1,3,4),(1,4,5),(2,3,4),(2,3,5)])
emit("two_fanos",7,cyc(7,(0,1,3))+cyc(7,(0,1,5))); emit("fano_twice",7,cyc(7,(0,1,3))*2)
for n,B in enumerate(json.load(open(os.path.join(out,"biplanes16.json"))),1): emit(f"biplane16_{n}",16,B)
print("designs written to",out)
