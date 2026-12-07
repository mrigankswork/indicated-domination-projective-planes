// Does a legal play of length `target` exist? (both players cooperating to prolong)
// State = dominated set X. Legal move: any y with N[y] \ X nonempty (some undominated z in N[y] can be indicated).
#include <cstdio>
#include <cstdint>
#include <vector>
#include <unordered_map>
#include <algorithm>
using namespace std;
int n; vector<uint64_t> N; uint64_t ALL; unordered_map<uint64_t,uint8_t> fail; long long nodes=0;
bool go(uint64_t X,int need){
  if(need<=0) return true;
  if(__builtin_popcountll(ALL&~X)<need) return false;
  auto it=fail.find(X); if(it!=fail.end() && need>=it->second) return false;
  nodes++;
  // try moves that dominate few new vertices first (heuristic only)
  vector<pair<int,int>> mv;
  for(int y=0;y<n;y++){ int g=__builtin_popcountll(N[y]&~X); if(g) mv.push_back({g,y}); }
  sort(mv.begin(),mv.end());
  for(auto&[g,y]:mv) if(go(X|N[y],need-1)) return true;
  auto &f=fail[X]; if(!f||need<f) f=need; return false;
}
int main(int argc,char**argv){ int p,b,k; if(scanf("%d %d",&p,&b)!=2) return 1; n=p+b; N.assign(n,0);
  for(int i=0;i<n;i++) N[i]=1ULL<<i;
  for(int j=0;j<b;j++){ if(scanf("%d",&k)!=1) return 1; for(int t=0;t<k;t++){int x; if(scanf("%d",&x)!=1) return 1; N[x]|=1ULL<<(p+j); N[p+j]|=1ULL<<x;}}
  ALL=(n==64)?~0ULL:((1ULL<<n)-1);
  int target=b+1; bool ok=go(0,target);
  printf("b=%d: play of length %d exists? %s   (states explored %lld)\n",b,target,ok?"YES":"no",nodes);}
