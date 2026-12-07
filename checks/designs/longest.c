// longest possible play (both players maximise): checks "every play lasts <= b"
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int n; uint32_t N[32], ALL; uint8_t *memo;
int f(uint32_t X){ if(X==ALL) return 0; if(memo[X]) return memo[X]-1; int best=0;
  for(int z=0;z<n;z++) if(!(X>>z&1)){ uint32_t c=N[z]; while(c){int y=__builtin_ctz(c); c&=c-1; int v=1+f(X|N[y]); if(v>best) best=v;}}
  memo[X]=best+1; return best;}
int main(){int p,b,k; if(scanf("%d %d",&p,&b)!=2) return 1; n=p+b; for(int i=0;i<n;i++) N[i]=1u<<i;
  for(int j=0;j<b;j++){ if(scanf("%d",&k)!=1) return 1; for(int t=0;t<k;t++){int x; if(scanf("%d",&x)!=1) return 1; N[x]|=1u<<(p+j); N[p+j]|=1u<<x;}}
  ALL=(1u<<n)-1; memo=calloc((size_t)1<<n,1); printf("b=%d longest_play=%d\n",b,f(0));}
