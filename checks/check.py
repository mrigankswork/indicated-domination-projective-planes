# Checks of every step of the hand proof on real planes (PG(2,q), q = 3,4,5,7,8,9, and the Hall plane of order 9). Exact integers only.
import random, sys, itertools
def field(q):
    if q in (2,3,5,7): return [[(a+b)%q for b in range(q)] for a in range(q)], [[a*b%q for b in range(q)] for a in range(q)]
    p,n,mod={4:(2,2,[1,1]),8:(2,3,[1,1,0]),9:(3,2,[2,2])}[q]   # x^n = -(mod), GF(9): x^2 = -(2+2x)... checked below by the plane axioms
    dig=lambda a:[a//p**i%p for i in range(n)]; und=lambda d:sum(x*p**i for i,x in enumerate(d))
    add=[[und([(x+y)%p for x,y in zip(dig(a),dig(b))]) for b in range(q)] for a in range(q)]
    def mul(a,b):
        r=[0]*(2*n-1)
        for i,x in enumerate(dig(a)):
            for j,y in enumerate(dig(b)): r[i+j]=(r[i+j]+x*y)%p
        for k in range(2*n-2,n-1,-1):
            c=r[k]; r[k]=0
            for i,m in enumerate(mod): r[k-n+i]=(r[k-n+i]-c*m)%p
        return und(r[:n])
    return add,[[mul(a,b) for b in range(q)] for a in range(q)]
def pg(q):
    A,M=field(q); pts=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,b) for b in range(q)]+[(0,0,1)]
    f=lambda x,y:A[A[M[x[0]][y[0]]][M[x[1]][y[1]]]][M[x[2]][y[2]]]
    return [sum(1<<i for i,x in enumerate(pts) if f(x,y)==0) for y in pts]
def hall9():
    # affine translation plane over the regular nearfield of order 9: a*b = ab if b is a square, else a^3 b
    A,M=field(9); sq={M[x][x] for x in range(1,9)}; cube=lambda a:M[a][M[a][a]]
    mul=lambda a,b:0 if b==0 or a==0 else (M[a][b] if b in sq else M[cube(a)][b])
    P=lambda x,y:9*x+y; L=[]
    for m in range(9):
        for c in range(9): L.append(sum(1<<P(x,A[mul(x,m)][c]) for x in range(9))|1<<(81+m))
    for x in range(9): L.append(sum(1<<P(x,y) for y in range(9))|1<<90)
    L.append(sum(1<<(81+i) for i in range(10))); return L
def okplane(L,q):
    v=q*q+q+1; return len(L)==v and all(bin(l).count('1')==q+1 for l in L) and all(bin(a&b).count('1')==1 for a,b in itertools.combinations(L,2))
pc=lambda x:bin(x).count('1')
def bits(x):
    while x: b=x&-x; yield b.bit_length()-1; x^=b
class G:
    def __init__(s,L,q): s.L=L;s.q=q;s.v=len(L);s.F=(1<<s.v)-1;s.P=[sum(1<<j for j,l in enumerate(L) if l>>i&1) for i in range(s.v)]
    def dual(s): return G(s.P,s.q)
def st(g,S,T):
    dp=S;dl=T
    for l in bits(T): dp|=g.L[l]
    for p in bits(S): dl|=g.P[p]
    return dp&~S, g.F&~dp, dl&~T, g.F&~dl     # R, U, R*, W
tau=lambda q,j:(q-j)*(q-j+1)//2
def Kf(lines,S): return sum((k-1)*(k-2)//2 for k in (pc(l&S) for l in lines) if k>=1)
def stats(g,S,T):
    R,U,Rs,W=st(g,S,T); K=Kf(g.L,S)+Kf(g.P,T); cov=0
    for l in bits(T): cov|=g.L[l]
    a=pc(S&~cov); b=sum(1 for l in bits(T) if not g.L[l]&S); e=g.q**2+g.q-pc(R)-pc(Rs); return R,U,Rs,W,K,a,b,e
def replies(g,z):
    return [(1<<z[1],0)]+[(0,1<<l) for l in bits(g.P[z[1]])] if z[0]=='p' else [(0,1<<z[1])]+[(1<<p,0) for p in bits(g.L[z[1]])]
def points_move(g,U,W):
    for u in bits(U):
        if g.P[u]&W: return ('p',u)
def lines_move(g,U,W):
    for l in bits(W):
        if g.L[l]&U: return ('l',l)
def play(g,rng,staller,check=True):
    q=g.q;S=T=0;mode=None;pe=None
    while True:
        R,U,Rs,W,K,a,b,e=stats(g,S,T);s,t=pc(S),pc(T)
        if check: assert e==tau(q,s)+tau(q,t)-K-a-b, 'identity'; assert pe is None or e<=pe,'monotone'
        pe=e
        if not U and not W: return s+t,mode
        z=None
        if e<0: mode=mode or 'e<0'
        if mode is None and max(s,t)>=q:
            if s<=q-1 and K+a>tau(q,t): assert pc(Rs)>=s; mode='lines'
            elif t<=q-1 and K+b>tau(q,s): assert pc(R)>=t; mode='points'
            elif t==q and s<=q-1:
                assert K==0 and a==0 and pc(U)==(q*q-q+2)//2
                dbl=[p for p in range(g.v) if pc(g.P[p]&T)>=2]; D=sum(1<<p for p in dbl); ext=[l for l in range(g.v) if not T>>l&1 and not g.L[l]&D]; assert len(ext)<=2,'ext'
                bad=0
                for l in ext: bad|=g.L[l]
                z=('p',next(bits(U&~bad)))
            elif s==q and t<=q-1:
                assert K==0 and b==0 and pc(W)==(q*q-q+2)//2
                D=sum(1<<l for l in range(g.v) if pc(g.L[l]&S)>=2); ext=[p for p in range(g.v) if not S>>p&1 and not g.P[p]&D]; assert len(ext)<=2,'ext'
                bad=0
                for p in ext: bad|=g.P[p]
                z=('l',next(bits(W&~bad)))
            else: raise AssertionError('no rule (%d,%d)'%(s,t))
        if z is None:
            if mode=='points': z=points_move(g,U,W)
            elif mode=='lines': z=lines_move(g,U,W)
            if z is None: z=rng.choice([('p',u) for u in bits(U)]+[('l',l) for l in bits(W)])
        c=replies(g,z); S2,T2=staller(g,S,T,c,rng); S|=S2;T|=T2
def rnd(g,S,T,c,rng): return rng.choice(c)
def greedy(g,S,T,c,rng):
    best=[];bv=None
    for x in c:
        R,U,Rs,W=st(g,S|x[0],T|x[1]);k=pc(R)+pc(Rs)
        if bv is None or k<bv: bv=k;best=[x]
        elif k==bv: best.append(x)
    return rng.choice(best)
def mixed(g,S,T,c,rng): return greedy(g,S,T,c,rng) if rng.random()<.8 else rnd(g,S,T,c,rng)
def arcs(g,S,T,c,rng):
    best=[];bv=None
    for x in c:
        R,U,Rs,W,K,a,b,e=stats(g,S|x[0],T|x[1]); k=(K*100+a+b-e)
        if bv is None or k<bv: bv=k;best=[x]
        elif k==bv: best.append(x)
    return rng.choice(best)
if __name__=='__main__':
    rng=random.Random(1)
    for name,L,q,n in [('PG(2,4)',pg(4),4,1500),('PG(2,5)',pg(5),5,600),('PG(2,7)',pg(7),7,120),('PG(2,8)',pg(8),8,60),('PG(2,9)',pg(9),9,30),('Hall(9)',hall9(),9,30)]:
        assert okplane(L,q),name; g=G(L,q); out=[]
        for sn,f in (('random',rnd),('greedy',greedy),('mixed',mixed),('arcs',arcs)):
            m=0;modes={}
            for _ in range(n): t,mo=play(g,rng,f); m=max(m,t); modes[mo]=modes.get(mo,0)+1
            assert m<=g.v; out.append('%s max %d %s'%(sn,m,modes))
        print(name,'v =',g.v,'|','; '.join(out),flush=True)
