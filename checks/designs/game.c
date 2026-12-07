// Indicated domination game, written from scratch. f(X)=0 if X=all;
// else 1 + min_{z notin X} max_{y in N[z]} f(X | N[y]). X = dominated set.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int n; uint32_t N[32], ALL; uint8_t *memo;
int f(uint32_t X){
  if(X==ALL) return 0;
  if(memo[X]) return memo[X]-1;
  int best=99;
  for(int z=0;z<n;z++) if(!(X>>z&1)){
    int worst=-1; uint32_t c=N[z];
    while(c){ int y=__builtin_ctz(c); c&=c-1;
      int v=f(X|N[y]); if(v>worst) worst=v; if(worst+1>=best) break; }
    if(worst+1<best) best=worst+1;
  }
  memo[X]=best+1; return best;
}
int main(){ int p,b,k; scanf("%d %d",&p,&b); n=p+b;
  for(int i=0;i<n;i++) N[i]=1u<<i;
  for(int j=0;j<b;j++){ scanf("%d",&k); for(int t=0;t<k;t++){int x; scanf("%d",&x);
      N[x]|=1u<<(p+j); N[p+j]|=1u<<x; } }
  ALL=(n==32)?0xffffffffu:((1u<<n)-1); memo=calloc((size_t)1<<n,1);
  printf("points=%d blocks=%d gamma_i=%d\n",p,b,f(0)); }
