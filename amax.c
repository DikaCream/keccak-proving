// Exhaustive max arity of a "silent, delta=0" linked-CRT place (pr-34 LinkedRange Good+Silent)
// For monic g of degree n over GF(2): find max a s.t. exist distinct w_1..w_a in polys of deg<=n-2
// with w_j^2 mod g NOT in span{ w_s w_t mod g : s<=t, (s,t)!=(j,j) } for every j.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
static int n; static u32 g; static u32 *prod; static int NV;
static u32 mulmod(u32 a,u32 b){u32 r=0;for(int i=0;i<32;i++) if(b>>i&1) r^=a<<i; // deg<=2n-4
  for(int i=31;i>=n;i--) if(r>>i&1) r^=g<<(i-n); return r;}
// rank-insert into basis indexed by top bit
static int ins(u32 *B,u32 v){for(int i=n-1;i>=0;i--) if(v>>i&1){ if(!B[i]){B[i]=v;return 1;} v^=B[i];} return 0;}
static int valid(int *S,int a){ // check all j
  for(int j=0;j<a;j++){u32 B[32];memset(B,0,sizeof B);
    for(int s=0;s<a;s++)for(int t=s;t<a;t++){ if(s==j&&t==j) continue; ins(B,prod[S[s]*NV+S[t]]);}
    if(!ins(B,prod[S[j]*NV+S[j]])) return 0;}
  return 1;}
static int best; static int bestS[64]; static int S[64]; static long nodes;
static void dfs(int a,int *cand,int nc){
  if(a>best){best=a;memcpy(bestS,S,sizeof(int)*a);}
  if(a+nc<=best) return;
  int *nx=malloc(sizeof(int)*nc);
  for(int i=0;i<nc;i++){ if(a+(nc-i)<=best) break; S[a]=cand[i]; int m=0;
    for(int k2=i+1;k2<nc;k2++){S[a+1]=cand[k2]; if(valid(S,a+2)) nx[m++]=cand[k2];}
    nodes++; dfs(a+1,nx,m);}
  free(nx);}
int main(int argc,char**argv){ int nlo=atoi(argv[1]),nhi=atoi(argv[2]);
  for(n=nlo;n<=nhi;n++){ NV=1<<(n-1); prod=malloc(sizeof(u32)*NV*NV);
   for(u32 low=0;low<(1u<<n);low++){ g=(1u<<n)|low;
    for(int x=0;x<NV;x++)for(int y=0;y<NV;y++) prod[x*NV+y]=mulmod(x,y);
    int cand[1<<12],nc=0; for(int v=1;v<NV;v++){S[0]=v; if(valid(S,1)) cand[nc++]=v;}
    best=0;nodes=0; dfs(0,cand,nc);
    printf("%d %u %d",n,g,best); for(int i=0;i<best;i++) printf(" %d",bestS[i]); printf("\n"); fflush(stdout);}
   free(prod);}
}
