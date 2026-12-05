# For hypothetical centers / one extra silent place of degree 10..14 (any type), minimal arity needed
# to beat 2k-12 for some k in [30,64] against the exact deg<=9 center+silent catalog.
import sys
sys.argv=['dp.py']
exec(open('dp.py').read().split('rows=[]')[0])
NIRR.update({11:186,12:335,13:630,14:1161})
def types_of_degree(n):
    parts=[(d,e) for d in range(1,n+1) for e in range(1,n//d+1)]
    out=[]
    def rec(i,rem,cur):
        if rem==0:
            c=Counter(d for d,e in cur)
            if all(c[d]<=NIRR[d] for d in c): out.append(tuple(sorted(cur)))
            return
        if i==len(parts): return
        d,e=parts[i]
        for m in range(0,rem//(d*e)+1): rec(i+1,rem-m*d*e,cur+[(d,e)]*m)
    rec(0,n,[]); return out
# baseline best over the known catalog
base=[INF]*(K+1)
for t,a in CEN.items():
    if nrat(t)>2: continue
    used=Counter(d for d,e in t)
    if any(used[d]>NIRR[d] for d in used): continue
    nc=best_noncenter(used); n=sum(d*e for d,e in t)
    for k in range(K+1): base[k]=min(base[k],n+nc[max(0,k-a)])
def capC(n): return min((3*n+8)//5,(2*n+3)//3)
def capS(n): return min((3*(n-1)+8)//5,(2*(n-1)+3)//3)
print('center mode')
surv=[]
for n in range(10,15):
    cnt=0;ok=0
    for t in types_of_degree(n):
        if nrat(t)>2: continue
        used=Counter(d for d,e in t); nc=best_noncenter(Counter({d:min(used[d],NIRR[d]) for d in used if d<=10}))
        need=min((a for a in range(1,40) if any(n+nc[max(0,k-a)]<=2*k-13 for k in range(30,65))),default=None)
        cnt+=1
        if need is not None and need<=capC(n): ok+=1; surv.append((n,need,t))
    print(n,'types',cnt,'cap',capC(n),'surviving (need<=cap)',ok)
open('surv_center.txt','w').write('\n'.join(f"{n} {need} | {' '.join(f'{d}^{e}' for d,e in t)}" for n,need,t in surv))
