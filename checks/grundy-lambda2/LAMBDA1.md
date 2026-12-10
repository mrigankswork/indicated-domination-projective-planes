# The λ = 1 half of Conjecture G (Claude, 2026-12-09)

**Result.** For every 2-(v,k,1) design D with 2 <= k < v: γ_gr(H(D)) = b + 1.
Status: proved below by two independent routes (an explicit play, and Bacsó et al. Theorem 17).
Not new mathematics in any strong sense: it is a short corollary. Unrefereed.

## 1. Exact statement of Bacsó–Brešar–Kuenzel–Rall, Theorem 17

Source: G. Bacsó, B. Brešar, K. Kuenzel, D. F. Rall, *Graphs with equal Grundy domination and
independence number*, Discrete Optimization 48 (2023) 100777, doi:10.1016/j.disopt.2023.100777;
arXiv 2212.01335v2 (9 Mar 2023). Read from the arXiv v2 PDF (claude/papers/, page 12).
Theorem numbering checked against arXiv v2 only; the journal version was not opened.

Verbatim (arXiv v2, p. 12):
> **Theorem 17.** A bipartite graph G with girth at least 6 is in F if and only if G = K1 or G is a star K1,r, where r ≥ 1.

Definitions it depends on (p. 4, §1.2):
> "we let F denote the class of twin-free, connected graphs G for which Γ(G) = γgr(G). In addition we let Fα be the subclass of F consisting of those G ∈ F such that α(G) = γgr(G)."

and Theorem 1 (Cockayne et al., quoted p. 3): if G is bipartite, α(G) = Γ(G) = IR(G).

**Correction to STATEMENT.md's paraphrase.** STATEMENT.md says "a connected bipartite graph of girth
at least 6 has γ_gr equal to its independence number only if it is a star". The theorem as stated
also needs **twin-free** (membership in F includes it). For bipartite G, Γ = α (Theorem 1), so
"G ∈ F" is the same as "G twin-free, connected and γ_gr = α". The paraphrase is right once
twin-free is added. ("Twins" is used in the sense N[u] = N[v]: the paper's reduction "Γ(G) = Γ(G-u)
and γgr(G) = γgr(G-u)" for a twin u, and stars K1,r with r >= 2 being in F, only make sense for
closed twins. H(D) is twin-free in both senses, see below, so the distinction does not matter here.)

## 2. Route A: an explicit play of length b + 1 (no citation needed)

Hypotheses used: λ = 1 (H1), k >= 2 (H2). Notation: N[x] = closed neighbourhood in H(D).

Fix a point p, a block B through p, and a point q ∈ B \ {p} (exists by H2). Play:
1. the r - 1 blocks through p other than B, in any order;
2. the point p;
3. the block B;
4. the b - r blocks not through p, in any order.

Length: (r - 1) + 1 + 1 + (b - r) = b + 1. Legality, move by move:
- Step 1: blocks are pairwise non-adjacent and no point has been selected, so each selected block
  is itself undominated when selected.
- Step 2: B is undominated: it was not selected, blocks are not adjacent to blocks, and no point
  was selected. B ∈ N[p]. (p itself is already dominated if r >= 2; that is irrelevant.)
- Step 3: q is undominated: q was not selected, p is not adjacent to q (both points), and a block
  from step 1 contains q only if it contains both p and q; by H1 the only such block is B, which
  is excluded from step 1. q ∈ N[B].
- Step 4: a block C not through p is undominated: the only selected point is p ∉ C, and blocks
  are not adjacent. Each C dominates itself.

So γ_gr(H(D)) >= b + 1. Machine check: `claude/lambda1_play.py` builds this play for 12 Steiner
systems (Fano, cyclic STS(13), PG(2,3), PG(2,4), AG(2,3), PG(3,2) lines, K_3..K_8 edges) and
every play is replayed by the trivial checker `checks/replay_play.py` (all OK, lengths b + 1).
Plays saved in `data/lambda1_*.json`.

**Where it breaks for λ >= 2 (hint for task 4):** in step 3, every point q ∈ B \ {p} lies on
λ - 1 >= 1 further blocks through p, all selected in step 1, so B footprints nothing. A b + 1 play
for λ >= 2 would have to leave out of step 1, for some q, all the λ - 1 other blocks through p and q.

## 3. Route B: via Theorem 17

H(D) for λ = 1, 2 <= k < v:
- bipartite (points | blocks);
- connected: any two points lie on a common block, every block has k >= 2 points;
- girth >= 6: a 4-cycle would be two points on two common blocks, against λ = 1;
- not K1 or a star: it contains a 6-cycle (three points not on one block exist because k < v:
  take a block B, a point x ∉ B, and two points of B; the three lines joining them give a 6-cycle);
- twin-free (closed twins): adjacent p ∈ B with N[p] = N[B] would force {p} ∪ (blocks through p)
  = {B} ∪ (points of B), i.e. r = 1 and k = 1, against k >= 2. (Also no open twins: repeated
  blocks would put a pair on two blocks; two points on the same r blocks would give r = λ, i.e. k = v.)

So H(D) ∉ F by Theorem 17, i.e. Γ(H) != γ_gr(H). As Γ <= γ_gr for every graph (inequality (3)
of the paper) and Γ = α for bipartite graphs (Theorem 1), γ_gr(H) >= α(H) + 1 >= b + 1, since the
b blocks are independent. (Hall's condition, used in STATEMENT.md to get α = b, is not needed:
α >= b is enough.)

## 4. Upper bound and conclusion

γ_gr(H(D)) <= b + 1 holds for every 2-design with k < v (ref/DESIGNS.md, Theorem 3). I rechecked
the proof: with u_p = (a_p, 1), w_p = (a_p, -λ), u_B = w_B = (e_B, 0) in R^{b+1}, one gets
u_x · w_y != 0 exactly when x ∈ N[y] (points: u_p·w_q = λ - λ = 0 for p != q, u_p·w_p = r - λ > 0
since k < v); for a legal play y_1..y_L with footprinted x_i ∈ N[y_i] \ ∪_{j<i} N[y_j], the matrix
(u_{x_i} · w_{y_j}) is upper triangular with nonzero diagonal, so L <= b + 1. (Rank bound: Lin 2019,
Theorem 3.1; Barioli et al. 2009.)

Hence **γ_gr(H(D)) = b + 1 for every 2-(v,k,1) design with 2 <= k < v.** ∎

The hypothesis k < v matters only for the upper bound. With k = v and λ = 1 the design is a single
block on all v points, so b = 1 and H = K_{1,v}, a star, with γ_gr(H) = v (play the v leaves one at
a time; each footprints itself). For v = 2 this is P_3 with γ_gr = 2 = b + 1, but for every v >= 3
γ_gr = v > b + 1 = 2, so the formula fails there; k < v is in Conjecture G's hypotheses.
