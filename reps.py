# enumerate center-modulus types of degree n and a representative g for each
import sys; sys.path.insert(0,'.')
from fac import deg, irreducible, factor
from collections import Counter
def pmul(a,b):
    r=0
    for i in range(b.bit_length()):
        if b>>i&1: r^=a<<i
    return r
IRR={}
for d in range(1,15): IRR[d]=[q for q in range(1<<d,1<<(d+1)) if irreducible(q)]
def typ(g):
    c=Counter(factor(g)); return tuple(sorted((deg(q),e) for q,e in c.items()))
def types_of_degree(n):
    # multisets of (d,e) with sum d*e = n, count of parts with degree d <= #irreducibles of degree d
    parts=[(d,e) for d in range(1,n+1) for e in range(1,n//d+1)]
    out=[]
    def rec(i,rem,cur):
        if rem==0:
            c=Counter(d for d,e in cur)
            if all(c[d]<=len(IRR[d]) for d in c): out.append(tuple(sorted(cur)))
            return
        if i==len(parts): return
        d,e=parts[i]
        for m in range(0,rem//(d*e)+1):
            rec(i+1,rem-m*d*e,cur+[(d,e)]*m)
    rec(0,n,[]); return out
def rep(t):
    used=Counter(); g=1
    for d,e in sorted(t):
        q=IRR[d][used[d]]; used[d]+=1
        for _ in range(e): g=pmul(g,q)
    return g
if __name__=='__main__':
    n=int(sys.argv[1])
    for t in types_of_degree(n):
        g=rep(t); assert deg(g)==n and typ(g)==tuple(sorted(t))
        print(g, ' '.join(f'{d}^{e}' for d,e in t))
