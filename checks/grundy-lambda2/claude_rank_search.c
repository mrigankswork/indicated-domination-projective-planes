/* Claude's exhaustive decision, C port of checks/claude_rank_search.py (same algorithm).
 * Does H(D) have a legal play of length L?  Written from the definitions; Sol's code not read.
 *
 * stdin:  v b L np p_1 .. p_np   then b lines: k followed by the k points (0-based)
 * stdout: "NO nodes=.. rank_prunes=.. memo_clears=.."  or  "YES y_1 .. y_L" (vertex ids:
 *         0..v-1 points, v..v+b-1 blocks).
 * State U = undominated set (bitmask, v+b <= 64). search(U,t): can t more legal moves be made?
 * Prunes: (1) rank bound over F_p for each given prime p (caller guarantees p does not divide
 * r - lambda): continuation <= |U & blocks| + rank_p(point rows of U on cols = blocks not in U, plus
 * the all-ones column); (2) failure memo U -> least t known impossible (cleared when full; clearing
 * only loses cached facts, never soundness). Moves with equal footprint N[y] & U are tried once.
 * Optional (header flag MIN=1): only moves whose footprint is inclusion-minimal are tried. Sound because
 * f is monotone: U' subset of U implies f(U') <= f(U) (a legal continuation from U' stays legal from U,
 * each footprint only grows), and F_y subset of F_z gives U minus F_z subset of U minus F_y.
 * Optional (header flag SING=1): if some move has a one-vertex footprint {x}, only that move is tried.
 * Sound (proof re-derived by Claude, claude/SEARCH-NOTES.md): take an optimal continuation S from U and
 * put y first. Footprints along S are disjoint, so at most one move of S footprinted x; only that
 * move can lose its whole footprint (exactly when it was {x}), and it is then dropped. Every other
 * footprint is unchanged (x is now dominated by y instead). Length does not decrease.
 * stdin header is then:  v b L np p_1 .. p_np MIN SING
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint64_t u64;
static int v, b, n, L, np, primes[8];
static u64 nb[64];
static int inc[64][64]; /* inc[p][j] */
static long long nodes = 0, rank_prunes = 0, memo_clears = 0;
static int path[64], depth = 0, use_min = 0, use_sing = 0;

/* failure memo: open addressing */
#define MEMO_BITS 22
#define MEMO_SIZE (1u << MEMO_BITS)
static u64 *mkey;
static unsigned char *mval; /* 0 = empty, else least failed t */
static unsigned mcount = 0;

static inline unsigned hsh(u64 x) {
  x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33;
  return (unsigned)(x & (MEMO_SIZE - 1));
}
static int memo_get(u64 U) {
  unsigned h = hsh(U);
  while (mval[h]) { if (mkey[h] == U) return mval[h]; h = (h + 1) & (MEMO_SIZE - 1); }
  return 255;
}
static void memo_put(u64 U, int t) {
  if (mcount > MEMO_SIZE / 10 * 7) { memset(mval, 0, MEMO_SIZE); mcount = 0; memo_clears++; }
  unsigned h = hsh(U);
  while (mval[h]) {
    if (mkey[h] == U) { if (t < mval[h]) mval[h] = (unsigned char)t; return; }
    h = (h + 1) & (MEMO_SIZE - 1);
  }
  mkey[h] = U; mval[h] = (unsigned char)t; mcount++;
}

static int rank_mod_p(int rows, int cols, int M[64][65], int p) {
  int r = 0;
  for (int c = 0; c < cols && r < rows; c++) {
    int piv = -1;
    for (int i = r; i < rows; i++) if (M[i][c] % p) { piv = i; break; }
    if (piv < 0) continue;
    if (piv != r) for (int j = 0; j < cols; j++) { int t = M[r][j]; M[r][j] = M[piv][j]; M[piv][j] = t; }
    int a = M[r][c] % p, inv = 1;
    for (int e = 0; e < p - 2; e++) inv = (inv * a) % p; /* a^(p-2) */
    for (int j = 0; j < cols; j++) M[r][j] = (M[r][j] * inv) % p;
    for (int i = 0; i < rows; i++) if (i != r && M[i][c] % p) {
      int f = M[i][c] % p;
      for (int j = 0; j < cols; j++) M[i][j] = ((M[i][j] - f * M[r][j]) % p + p) % p;
    }
    r++;
  }
  return r;
}

static int bound(u64 U) {
  int nbl = 0, cols[65], nc = 0, up[64], npt = 0;
  for (int j = 0; j < b; j++) { if ((U >> (v + j)) & 1) nbl++; else cols[nc++] = j; }
  for (int p = 0; p < v; p++) if ((U >> p) & 1) up[npt++] = p;
  if (npt == 0) return nbl;
  int best = 1 << 30;
  for (int q = 0; q < np; q++) {
    int M[64][65];
    for (int i = 0; i < npt; i++) {
      for (int c = 0; c < nc; c++) M[i][c] = inc[up[i]][cols[c]];
      M[i][nc] = 1;
    }
    int rk = rank_mod_p(npt, nc + 1, M, primes[q]);
    if (rk < best) best = rk;
  }
  return nbl + best;
}

static int search(u64 U, int t) {
  if (t <= 0) return 1;
  nodes++;
  if (memo_get(U) <= t) return 0;
  if (bound(U) < t) { rank_prunes++; memo_put(U, t); return 0; }
  u64 seen[64]; int who[64], ns = 0;
  for (int y = 0; y < n; y++) {
    u64 F = nb[y] & U;
    if (!F) continue;
    int dup = 0;
    for (int i = 0; i < ns; i++) if (seen[i] == F) { dup = 1; break; }
    if (dup) continue;
    who[ns] = y; seen[ns++] = F;
  }
  if (use_sing) {
    for (int i = 0; i < ns; i++)
      if ((seen[i] & (seen[i] - 1)) == 0) { /* one-vertex footprint */
        path[depth++] = who[i];
        if (search(U & ~nb[who[i]], t - 1)) return 1;
        depth--;
        memo_put(U, t);
        return 0;
      }
  }
  for (int i = 0; i < ns; i++) {
    if (use_min) {
      int dominated = 0; /* some other footprint strictly inside seen[i] */
      for (int j = 0; j < ns; j++)
        if (j != i && (seen[j] & ~seen[i]) == 0 && seen[j] != seen[i]) { dominated = 1; break; }
      if (dominated) continue;
    }
    path[depth++] = who[i];
    if (search(U & ~nb[who[i]], t - 1)) return 1;
    depth--;
  }
  memo_put(U, t);
  return 0;
}

int main(void) {
  if (scanf("%d %d %d %d", &v, &b, &L, &np) != 4) return 2;
  for (int i = 0; i < np; i++) if (scanf("%d", &primes[i]) != 1) return 2;
  if (scanf("%d %d", &use_min, &use_sing) != 2) return 2;
  n = v + b;
  if (n > 64 || L > 254) { fprintf(stderr, "too large\n"); return 2; }
  for (int p = 0; p < v; p++) nb[p] = 1ULL << p;
  for (int j = 0; j < b; j++) {
    int k; if (scanf("%d", &k) != 1) return 2;
    nb[v + j] = 1ULL << (v + j);
    for (int i = 0; i < k; i++) {
      int p; if (scanf("%d", &p) != 1 || p < 0 || p >= v) return 2;
      inc[p][j] = 1; nb[v + j] |= 1ULL << p; nb[p] |= 1ULL << (v + j);
    }
  }
  mkey = malloc(sizeof(u64) * MEMO_SIZE); mval = calloc(MEMO_SIZE, 1);
  if (!mkey || !mval) return 3;
  u64 full = (n == 64) ? ~0ULL : ((1ULL << n) - 1);
  if (search(full, L)) {
    printf("YES");
    for (int i = 0; i < depth; i++) printf(" %d", path[i]);
    printf("\n");
  } else {
    printf("NO nodes=%lld rank_prunes=%lld memo_clears=%lld\n", nodes, rank_prunes, memo_clears);
  }
  return 0;
}
