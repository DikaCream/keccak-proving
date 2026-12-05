def deg(a): return a.bit_length()-1
def pmod(a,b):
    while a and deg(a)>=deg(b): a^=b<<(deg(a)-deg(b))
    return a
def pdiv(a,b):
    q=0
    while a and deg(a)>=deg(b): s=deg(a)-deg(b); q|=1<<s; a^=b<<s
    return q,a
def irreducible(p):
    d=deg(p)
    for q in range(2,1<<(d//2+1)):
        if deg(q)>=1 and deg(q)<=d//2 and pmod(p,q)==0: return False
    return d>=1
def factor(p):
    fs=[];q=2
    while deg(p)>0:
        while True:
            qq,r=pdiv(p,q)
            if r==0 and irreducible(q): fs.append(q); p=qq
            else: break
        q+=1
        if deg(q)>deg(p) and deg(p)>0 and irreducible(p): fs.append(p); break
    return fs
