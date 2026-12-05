// Center/silent place arity for pr-34 LinkedAssembly.works, threshold decision with incremental checks.
// CENTER (sil=0): monic g, deg n; words w = any poly of deg <= n-1 (code 1..2^n-1);
//   Phi(s,t) = (w_s*w_t mod g) | (top(w_s)&top(w_t))<<n, top = coeff of x^(n-1); DIM = n+1.
// SILENT (sil=1): words of deg <= n-2; Phi(s,t) = w_s*w_t mod g; DIM = n.
// A set is realizable (rec with p linear, delta free for the center / delta=0 for silent) iff the
// diagonal vectors Phi(j,j) are linearly independent modulo W = span{Phi(s,t): s<t}.
// Downward closed; arity >= TH requires rank W(S) <= DIM-TH for every subset S of the final set.
// usage: center3 n TH sil g1 [g2 ...]   or   center3 n TH sil all
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
static int n,DIM,TH,SIL,NV; static u32 g; static u32 *prod;
static u32 mulmod(u32 a,u32 b){u32 r=0;for(int i=0;i<16;i++) if(b>>i&1) r^=a<<i;
  for(int i=31;i>=n;i--) if(r>>i&1) r^=g<<(i-n); return r;}
static inline int ins(u32 *B,u32 v){for(int i=DIM-1;i>=0;i--) if(v>>i&1){ if(!B[i]){B[i]=v;return 1;} v^=B[i];} return 0;}
#define P(x,y) prod[(size_t)(x)*NV+(y)]
static int S[64],a0,found,bestS[64]; static long nodes;
// W basis per depth
static u32 Wb[64][33]; static int Wr[64];
static int check(int a,u32 *W,int r,int c,u32 *Wout,int *rout){ // S[0..a-1] + c
  u32 B[33]; memcpy(B,W,sizeof(u32)*33); int rr=r;
  for(int s=0;s<a;s++){ rr+=ins(B,P(S[s],c)); if(rr>DIM-TH) return 0;}
  u32 C[33]; memcpy(C,B,sizeof C);
  for(int s=0;s<a;s++) if(!ins(C,P(S[s],S[s]))) return 0;
  if(!ins(C,P(c,c))) return 0;
  if(Wout){memcpy(Wout,B,sizeof(u32)*33);*rout=rr;}
  return 1;}
static void dfs(int a,int *cand,int nc){
  if(found) return;
  if(a>=TH){found=1;memcpy(bestS,S,sizeof(int)*a);return;}
  if(a+nc<TH) return;
  int *nx=malloc(sizeof(int)*(nc+1));
  for(int i=0;i<nc && !found;i++){ if(a+(nc-i)<TH) break;
    int c=cand[i]; check(a,Wb[a],Wr[a],c,Wb[a+1],&Wr[a+1]); S[a]=c; int m=0;
    for(int k=i+1;k<nc;k++) if(check(a+1,Wb[a+1],Wr[a+1],cand[k],NULL,NULL)) nx[m++]=cand[k];
    nodes++; dfs(a+1,nx,m);}
  free(nx);}
static int NW; static int kerdim(int c){ u32 B[33]; memset(B,0,sizeof B); int r=0; for(int i=0;i<NW;i++) r+=ins(B,P(c,1<<i)); return NW-r; }
static void run(u32 gg){ g=gg;
  for(int x=0;x<NV;x++)for(int y=0;y<NV;y++) P(x,y)=mulmod(x,y)|(SIL?0:((u32)((x>>(n-1))&(y>>(n-1))&1)<<n));
  int *cand=malloc(sizeof(int)*NV),nc=0; memset(Wb[0],0,sizeof Wb[0]);Wr[0]=0;
  int need=2*TH-1-DIM; long pre=0; for(int v=1;v<NV;v++) if(check(0,Wb[0],0,v,NULL,NULL)){pre++; if(kerdim(v)>=need) cand[nc++]=v;}
  fprintf(stderr,"g=%u cand %ld -> %d (kernel>=%d)\n",g,pre,nc,need);
  found=0;nodes=0; dfs(0,cand,nc);
  printf("%d %u %d %d",n,g,TH,found); if(found) for(int i=0;i<TH;i++) printf(" %d",bestS[i]); printf(" nodes=%ld\n",nodes); fflush(stdout); free(cand);}
int main(int argc,char**argv){ n=atoi(argv[1]);TH=atoi(argv[2]);SIL=atoi(argv[3]);
  DIM=SIL?n:n+1; NV=SIL?1<<(n-1):1<<n; NW=SIL?n-1:n; prod=malloc(sizeof(u32)*(size_t)NV*NV);
  if(!strcmp(argv[4],"all")) for(u32 low=0;low<(1u<<n);low++) run((1u<<n)|low);
  else for(int i=4;i<argc;i++) run(atoi(argv[i]));
}
