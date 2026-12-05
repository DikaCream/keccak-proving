# Build an explicit pr-34 Place (degree, code, cols, proj, delta) for the (7,9) center g=774 and check Good semantics.
import itertools
from xcheck import mulmod, deg
g=774; n=9; cols=[46,58,78,92,129,254,258]; a=len(cols)
def clmul(x,y):
    r=0
    for i in range(y.bit_length()):
        if y>>i&1: r^=x<<i
    return r
pairs=[(i,j) for i in range(a) for j in range(i,a)]
vec={}
for i,j in pairs:
    xy=clmul(cols[i],cols[j]); rem=mulmod(cols[i],cols[j],g); top=(xy>>(2*(n-1)))&1
    vec[i,j]=rem|(top<<n)
# solve, for each channel c, a functional f_c on n+1 bits with f_c(vec[i,j]) = [i==j==c]
import numpy as np
def solve(c):
    rows=[];rhs=[]
    for (i,j),v in vec.items():
        rows.append([(v>>b)&1 for b in range(n+1)]); rhs.append(1 if i==j==c else 0)
    M=np.array(rows,dtype=np.uint8); y=np.array(rhs,dtype=np.uint8)
    # gaussian elimination over GF(2)
    A=np.concatenate([M,y[:,None]],axis=1); r=0; piv=[]
    for col in range(n+1):
        p=next((k for k in range(r,len(A)) if A[k,col]),None)
        if p is None: continue
        A[[r,p]]=A[[p,r]]
        for k in range(len(A)):
            if k!=r and A[k,col]: A[k]^=A[r]
        piv.append(col); r+=1
    assert not any(A[k,-1] and not A[k,:-1].any() for k in range(len(A))), 'inconsistent'
    f=[0]*(n+1)
    for k,col in enumerate(piv): f[col]=int(A[k,-1])
    return f
F=[solve(c) for c in range(a)]
proj=[sum(F[c][b]<<c for c in range(a)) for b in range(n)]   # row b: bitvector over channels
delta=sum(F[c][n]<<c for c in range(a))
# Good check (pr-34 semantics): project(row)(rem) xor (top? carry:0) == unit_i if i==j else 0
ok=True
for i in range(a):
    for j in range(a):
        xy=clmul(cols[i],cols[j]); rem=mulmod(cols[i],cols[j],g)
        out=0
        for b in range(n):
            if rem>>b&1: out^=proj[b]
        if (xy>>(2*(n-1)))&1: out^=delta
        ok&= out==((1<<i) if i==j else 0)
        ok&= cols[i]<(1<<n)
print('Place: degree',n,'code',g,'cols',cols,'proj',proj,'delta',delta,'Good',ok, 'Silent', all(not (c>>(n-1))&1 for c in cols))
