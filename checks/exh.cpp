// Exhaustive check: Dominator follows the written strategy (free choices = lowest index), Staller tries EVERY reply. Reports the longest game. Positions with e < 0 are cut (e never increases and total = v+1+e at the end).
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <vector>
typedef uint64_t u64; int q,v; u64 LP[64],PL[64],FULL; int pt[64][3];
int add(int a,int b){return q==4?a^b:(a+b)%q;} int mul(int a,int b){ if(q!=4)return a*b%q; int r=0; for(int i=0;i<2;i++)if(b>>i&1)r^=a<<i; if(r&4)r^=7; return r&3;}
#define pc __builtin_popcountll
#define ctz __builtin_ctzll
struct H{u64 k;}; std::vector<u64> tab; u64 mask,cnt; 
u64 mix(u64 x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
bool ins(u64 S,u64 T){u64 k=(S<<31|T)+1,i=mix(k)&mask;while(tab[i]){if(tab[i]==k)return false;i=(i+1)&mask;}tab[i]=k;if(++cnt>mask*9/10){printf("table full\n");exit(2);}return true;}
int tau(int j){return (q-j)*(q-j+1)/2;}
int mx=0; u64 leaves=0,pruned=0;
void go(u64 S,u64 T){ if(!ins(S,T))return; u64 dp=S,dl=T,cov=0; for(u64 x=T;x;x&=x-1)cov|=LP[ctz(x)]; dp|=cov; for(u64 x=S;x;x&=x-1)dl|=PL[ctz(x)]; u64 R=dp&~S,U=FULL&~dp,Rs=dl&~T,W=FULL&~dl; int s=pc(S),t=pc(T);
 if(!U&&!W){leaves++; if(s+t>mx){mx=s+t;printf("longest so far %d (S=%llx T=%llx)\n",mx,(unsigned long long)S,(unsigned long long)T);fflush(stdout);} return;}
 int K=0,b=0; for(int l=0;l<v;l++){int k=pc(LP[l]&S);if(k>=1)K+=(k-1)*(k-2)/2;k=pc(PL[l]&T);if(k>=1)K+=(k-1)*(k-2)/2; if((T>>l&1)&&!(LP[l]&S))b++;} int a=pc(S&~cov),e=q*q+q-pc(R)-pc(Rs);
 if(e!=tau(s)+tau(t)-K-a-b){printf("IDENTITY FAILS\n");exit(1);}
 if(e<0){pruned++;return;} int z=-1; // point z, line v+z
 if(e>=0 && (s>=q||t>=q||1)){ 
  if(s<=q-1&&pc(Rs)>=s&&K+a>tau(t)){for(u64 x=W;x&&z<0;x&=x-1)if(LP[ctz(x)]&U)z=v+ctz(x);}
  else if(t<=q-1&&pc(R)>=t&&K+b>tau(s)){for(u64 x=U;x&&z<0;x&=x-1)if(PL[ctz(x)]&W)z=ctz(x);}
  else if(t==q&&s<=q-1){u64 D=0;for(int p=0;p<v;p++)if(pc(PL[p]&T)>=2)D|=1ULL<<p;u64 bad=0;for(int l=0;l<v;l++)if(!(T>>l&1)&&!(LP[l]&D))bad|=LP[l];u64 g=U&~bad;if(!g){printf("no good point\n");exit(1);}z=ctz(g);}
  else if(s==q&&t<=q-1){u64 D=0;for(int l=0;l<v;l++)if(pc(LP[l]&S)>=2)D|=1ULL<<l;u64 bad=0;for(int p=0;p<v;p++)if(!(S>>p&1)&&!(PL[p]&D))bad|=PL[p];u64 g=W&~bad;if(!g){printf("no good line\n");exit(1);}z=v+ctz(g);}
  else if(s>=q&&t>=q){printf("no rule at (%d,%d)\n",s,t);exit(1);} }
 if(z<0)z=U?ctz(U):v+ctz(W);
 if(z<v){go(S|1ULL<<z,T);for(u64 x=PL[z];x;x&=x-1)go(S,T|1ULL<<ctz(x));} else{go(S,T|1ULL<<(z-v));for(u64 x=LP[z-v];x;x&=x-1)go(S|1ULL<<ctz(x),T);} }
int main(int c,char**A){q=atoi(A[1]);int lg=c>2?atoi(A[2]):26; v=0;for(int a=0;a<q;a++)for(int b=0;b<q;b++){pt[v][0]=1;pt[v][1]=a;pt[v][2]=b;v++;}for(int b=0;b<q;b++){pt[v][0]=0;pt[v][1]=1;pt[v][2]=b;v++;}pt[v][0]=pt[v][1]=0;pt[v][2]=1;v++;FULL=(1ULL<<v)-1;
 for(int i=0;i<v;i++)for(int j=0;j<v;j++){int s=0;for(int k=0;k<3;k++)s=add(s,mul(pt[i][k],pt[j][k]));if(!s){LP[j]|=1ULL<<i;PL[i]|=1ULL<<j;}} mask=(1ULL<<lg)-1;tab.assign(mask+1,0); go(0,0); printf("q=%d v=%d: states %llu, finished games %llu, cut at e<0 (total <= v by the monotone count) %llu, longest finished game %d => %s\n",q,v,(unsigned long long)cnt,(unsigned long long)leaves,(unsigned long long)pruned,mx,mx<=v?"total <= v for every Staller play":"FAILS");}
