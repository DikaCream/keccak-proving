# Exact linked-CRT optimum over: one center of degree <= NC (exact arity catalog, types),
# plus pairwise-coprime silent places of degree <= 9 (exact catalog, types), all coprime to the center.
import sys; sys.path.insert(0,'.')
from fac import deg, factor
from collections import Counter
from itertools import combinations_with_replacement as cwr
NIRR={1:2,2:1,3:2,4:3,5:6,6:9,7:18,8:30,9:56,10:99}
def typ(g):
    c=Counter(factor(g)); return tuple(sorted((deg(q),e) for q,e in c.items()))
def lab2t(lab): return tuple(sorted(tuple(map(int,x.split('^'))) for x in lab.split()))
SIL={}
for l in open('amax_2_8.txt'):
    p=list(map(int,l.split())); t=typ(p[1]); SIL[t]=p[2]
for f in ('silent_9.txt','silent_10.txt'):
    for l in open(f):
        a,lab,_,_=l.split('|'); SIL[lab2t(lab)]=int(a.split()[2])
CEN={}
for l in open('c26.txt'):
    p=l.split(); CEN[typ(int(p[1]))]=int(p[2])
for n in (7,8,9):
    for l in open(f'exact_{n}.txt'):
        a,lab,_,_=l.split('|'); CEN[lab2t(lab)]=int(a.split()[2])
extra=sys.argv[1] if len(sys.argv)>1 else None
if extra:  # optional file of center types with LOWER bounds/hypothetical arities: "arity | label"
    for l in open(extra):
        a,lab=l.split('|')[:2]; CEN[lab2t(lab)]=int(a)
def nrat(t): return sum(1 for d,e in t if d==1)
# check: rational-free composite silent types never beat their prime-power split
PP={t[0]:a for t,a in SIL.items() if len(t)==1}
viol=[(t,a) for t,a in SIL.items() if len(t)>1 and nrat(t)==0 and a>sum(PP.get(p,0) for p in t)]
print('rational-free composite silent types beating split:',viol)
RAT=[(t,a) for t,a in SIL.items() if nrat(t)>0 and a>0]
K=64; INF=10**9
def knap(avail):
    # group knapsack over irreducibles of degree d>=2 (prime-power options), avail: Counter of free irreducibles
    dp=[INF]*(K+1); dp[0]=0
    for d in range(2,11):
        opts=[(PP[(d,e)],d*e) for e in range(1,10//d+1) if PP.get((d,e),0)>0]
        for _ in range(avail[d]):
            nd=dp[:]
            for a,c in opts:
                for s in range(K+1):
                    if dp[s]<INF:
                        t=min(K,s+a); 
                        if dp[s]+c<nd[t]: nd[t]=dp[s]+c
            dp=nd
    for s in range(K-1,-1,-1): dp[s]=min(dp[s],dp[s+1])
    return dp
cache={}
def best_noncenter(used):  # used: Counter of irreducibles by degree consumed by center
    key=tuple(sorted(used.items()))
    if key in cache: return cache[key]
    res=[INF]*(K+1)
    # choose up to 2 rational-containing silent places (each rational once); also rational prime powers
    freerat=NIRR[1]-used[1]
    choices=[()]
    R=[x for x in RAT]
    for i,x in enumerate(R):
        if nrat(x[0])<=freerat: choices.append((x,))
        for y in R[i:]:
            if nrat(x[0])+nrat(y[0])<=freerat: choices.append((x,y))
    for ch in choices:
        u=Counter(used); arity=0; cost=0
        for t,a in ch:
            for d,e in t: u[d]+=1
            arity+=a; cost+=sum(d*e for d,e in t)
        if any(u[d]>NIRR[d] for d in u): continue
        avail=Counter({d:NIRR[d]-u[d] for d in range(2,11)})
        kk=knap(avail)
        for s in range(K+1):
            v=cost+kk[max(0,s-arity)]
            if v<res[s]: res[s]=v
    cache[key]=res; return res
rows=[]
for t,a in CEN.items():
    if nrat(t)>2: continue
    used=Counter(d for d,e in t)
    if any(used[d]>NIRR.get(d,10**6) for d in used): continue
    nc=best_noncenter(used); n=sum(d*e for d,e in t)
    W=[n+nc[max(0,k-a)] for k in range(K+1)]
    rows.append((t,a,n,W))
glob={k:min(r[3][k] for r in rows) for k in range(30,65)}
print('min width over all centers deg<=%d:'%max(r[2] for r in rows))
print(' '.join(f'{k}:{glob[k]}({glob[k]-(2*k-12):+d})' for k in range(30,65)))
print('any below 2k-12:',[k for k in glob if glob[k]<2*k-12])
for k in (32,64):
    ties=sorted({(r[2],r[1],' '.join(f'{d}^{e}' for d,e in r[0])) for r in rows if r[3][k]==glob[k]})
    print(f'k={k} optimal centers:',ties[:12])
