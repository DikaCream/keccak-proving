// Exact max arity of a CENTER place of pr-34's LinkedAssembly.works (c = this place):
// monic g of degree n over GF(2); local words w_j of degree <= n-1 (not silent);
// decoder row j may read the remainder (w_s w_t mod g) AND the top coefficient
// coeff_{2n-2}(w_s w_t) = top(w_s)*top(w_t) (scaled by delta). So with
// Phi(s,t) = (w_s w_t mod g) + [top_s & top_t] * 2^n  in GF(2)^(n+1),
// arity a is realizable iff for all j: Phi(j,j) not in span{Phi(s,t): s<=t, (s,t)!=(j,j)}.
// usage: center NLO NHI TH [only_g]   (TH>0: decide whether an arity>=TH set exists; TH=0: exact max)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
static int n; static u32 g; static u32 *prod; static int NV;
static u32 mulmod(u32 a,u32 b){u32 r=0;for(int i=0;i<16;i++) if(b>>i&1) r^=a<<i;
  for(int i=31;i>=n;i--) if(r>>i&1) r^=g<<(i-n); return r;}
static int ins(u32 *B,u32 v){for(int i=n;i>=0;i--) if(v>>i&1){ if(!B[i]){B[i]=v;return 1;} v^=B[i];} return 0;}
static int valid(int *S,int a){
  for(int j=0;j<a;j++){u32 B[33];memset(B,0,sizeof B);
    for(int s=0;s<a;s++)for(int t=s;t<a;t++){ if(s==j&&t==j) continue; ins(B,prod[(size_t)S[s]*NV+S[t]]);}
    if(!ins(B,prod[(size_t)S[j]*NV+S[j]])) return 0;}
  return 1;}
static int best; static int bestS[64]; static int S[64]; static long nodes;
static void dfs(int a,int *cand,int nc){
  if(a>best){best=a;memcpy(bestS,S,sizeof(int)*a);}
  if(a+nc<=best) return;
  int *nx=malloc(sizeof(int)*(nc+1));
  for(int i=0;i<nc;i++){ if(a+(nc-i)<=best) break; S[a]=cand[i]; int m=0;
    for(int k2=i+1;k2<nc;k2++){S[a+1]=cand[k2]; if(valid(S,a+2)) nx[m++]=cand[k2];}
    nodes++; dfs(a+1,nx,m);}
  free(nx);}
int main(int argc,char**argv){ int nlo=atoi(argv[1]),nhi=atoi(argv[2]),TH=atoi(argv[3]); u32 only=argc>4?atoi(argv[4]):0;
  for(n=nlo;n<=nhi;n++){ NV=1<<n; prod=malloc(sizeof(u32)*(size_t)NV*NV);
   for(u32 low=0;low<(1u<<n);low++){ g=(1u<<n)|low; if(only && g!=only) continue;
    for(int x=0;x<NV;x++)for(int y=0;y<NV;y++) prod[(size_t)x*NV+y]=mulmod(x,y) | ((u32)((x>>(n-1))&(y>>(n-1))&1)<<n);
    int *cand=malloc(sizeof(int)*NV),nc=0; for(int v=1;v<NV;v++){S[0]=v; if(valid(S,1)) cand[nc++]=v;}
    best=TH>0?TH-1:0;nodes=0; dfs(0,cand,nc); if(TH>0 && best<TH) best=-1;
    printf("%d %u %d",n,g,best); for(int i=0;i<(best>0?best:0);i++) printf(" %d",bestS[i]); printf(" nodes=%ld\n",nodes); fflush(stdout); free(cand);}
   free(prod);}
}
