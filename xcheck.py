# Independent Python re-verification of every witness (no shared code with center3.c)
import itertools, sys
def deg(p): return p.bit_length()-1
def mulmod(a,b,g):
    r=0
    for i in range(b.bit_length()):
        if b>>i&1: r^=a<<i
    n=deg(g)
    while r and deg(r)>=n: r^=g<<(deg(r)-n)
    return r
def rank(vs):
    vs=list(vs); r=0
    piv=[]
    for v in vs:
        for p in piv: v=min(v,v^p)
        if v: piv.append(v); r+=1
    return r
def valid(g,ws,sil):
    n=deg(g)
    if any(w>=(1<<(n-1 if sil else n)) or w<=0 for w in ws): return False
    def Phi(x,y):
        v=mulmod(x,y,g)
        if not sil: v|=((x>>(n-1))&(y>>(n-1))&1)<<n
        return v
    # decoder criterion: for each j, Phi(j,j) outside span of all other pair products
    for j in range(len(ws)):
        others=[Phi(ws[s],ws[t]) for s in range(len(ws)) for t in range(s,len(ws)) if (s,t)!=(j,j)]
        if rank(others+[Phi(ws[j],ws[j])])==rank(others): return False
    # explicit decoder rows: solve r_j with r_j(others)=0, r_j(diag j)=1 by brute force over 2^DIM functionals
    return True
bad=0;tot=0
for f,sil in [('exact_7.txt',0),('exact_8.txt',0),('exact_9.txt',0),('silent_9.txt',1),('silent_10.txt',1)]:
    for l in open(f):
        a,lab,w,_=l.split('|'); p=a.split(); g=int(p[1]); ar=int(p[2]); ws=list(map(int,w.split()))
        tot+=1
        if len(ws)!=ar or not valid(g,ws,sil): bad+=1; print('BAD',f,l)
print('witnesses checked',tot,'bad',bad)
