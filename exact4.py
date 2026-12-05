import sys, subprocess, time
from concurrent.futures import ProcessPoolExecutor
def exact(args):
    n,g,label,start=args; t0=time.time(); best=None; wit=None; TH=start; log=[]
    while True:
        out=subprocess.run(['./center4',str(n),str(TH),SIL,str(g)],capture_output=True,text=True).stdout.split()
        if out[3]=='1': best=TH; wit=[int(x) for x in out[4:4+TH]]; TH+=1
        else: break
    return n,g,label,best,wit,round(time.time()-t0,1)
SIL=sys.argv[3] if len(sys.argv)>3 else '0'
if __name__=='__main__':
    n=int(sys.argv[1]); jobs=[]
    for l in open(f'reps_{n}.txt'):
        p=l.split(); jobs.append((n,int(p[0]),' '.join(p[1:]),1))
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv)>2 else 7) as ex:
        for r in ex.map(exact,jobs):
            print(r[0],r[1],r[3],'|',r[2],'|',' '.join(map(str,r[4])),'| t',r[5],flush=True)
