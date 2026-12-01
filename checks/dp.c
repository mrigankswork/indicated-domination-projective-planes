// Indicated domination game on the incidence graph of PG(2,q), q = 2, 3, exact DP over all dominated sets. Dominator indicates an undominated vertex x, Staller selects y in N[x]; value = number of moves.
#include <stdio.h>
#include <stdlib.h>
int main(int c,char**a){ int q=atoi(a[1]); int P[40][3],v=0;
  for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int z=0;z<q;z++){ int f=x?x:(y?y:z); if(f==1){P[v][0]=x;P[v][1]=y;P[v][2]=z;v++;} }
  int n=2*v; unsigned N[64]; for(int i=0;i<n;i++) N[i]=1u<<i;
  for(int i=0;i<v;i++)for(int j=0;j<v;j++) if((P[i][0]*P[j][0]+P[i][1]*P[j][1]+P[i][2]*P[j][2])%q==0){N[i]|=1u<<(v+j);N[v+j]|=1u<<i;}
  unsigned full=(1u<<n)-1; unsigned char*f=malloc((size_t)1<<n); f[full]=0;
  for(long X=(long)full-1;X>=0;X--){ int best=100; unsigned u=full&~(unsigned)X;
    for(unsigned t=u;t;t&=t-1){ int x=__builtin_ctz(t), m=0; for(unsigned s=N[x];s;s&=s-1){ int y=__builtin_ctz(s); int g=f[X|N[y]]; if(g>m)m=g; if(m+1>=best)break; } if(m+1<best)best=m+1; }
    f[X]=best; }
  printf("q=%d: value %d (q^2+q+1 = %d, q^2+q+2 = %d)\n",q,f[0],v,v+1);
  if(c>2){ FILE*o=fopen(a[2],"wb"); fwrite(f,1,(size_t)1<<n,o); fclose(o);} return 0; }
