import sys; sys.path.insert(0,'.')
from fac import *
from collections import defaultdict, Counter
def typ(g):
    c=Counter(factor(g)); return tuple(sorted((deg(q),e) for q,e in c.items()))
A={}
for l in open('amax_2_8.txt'):
    p=list(map(int,l.split())); A[p[1]]=p[2]
T=defaultdict(set)
for g,a in A.items(): T[typ(g)].add(a)
bad=[t for t,s in T.items() if len(s)>1]
print('silent types',len(T),'inconsistent',bad)
# center brute force n<=6 (c26.txt from center.c exact)
C={}
for l in open('c26.txt'):
    p=l.split(); C[int(p[1])]=int(p[2])
mism=0;cmp=0;CT=defaultdict(set)
for g,a in C.items():
    t=tuple(sorted(typ(g)+((1,1),))); CT[t].add(a)
    if t in T: cmp+=1; mism+= (T[t]!={a})
print('center n<=6:',len(C),'compared with silent type',cmp,'mismatches',mism,'center types inconsistent',[t for t,s in CT.items() if len(s)>1])
print('3-rational center types n<=6:',{t:s for t,s in CT.items() if sum(1 for d,e in t if d==1)>=3})
