# The indicated domination game on incidence graphs of 2-designs

Version 0.1, 8 December 2026. Companion to [PROOF.md](PROOF.md) (projective planes).
Found and written with AI assistance: OpenAI GPT-6.2 models via Codex found the proofs of Theorems 4-8; Anthropic Claude Opus 5.5 refereed every step and checked the computations with separately written programs ([checks/designs/](checks/designs/)).
**Not peer reviewed. No human expert has read it. Nothing in this file is formalised in Lean.** Corrections are very welcome (please open an issue).

## Summary

D is a 2-(v,k,λ) design with 2 <= k < v, b blocks and r = λ(v-1)/(k-1) blocks through each point. H(D) is its point-block incidence graph. γ_i is the indicated domination number. γ_gr is the Grundy domination number, which equals the length of the longest legal play (both players cooperating to prolong the game).

| | statement | status |
|---|---|---|
| Thm 3 | b <= γ_i <= γ_gr <= b+1 for every design | proof below; the rank method is known (Lin; Barioli et al.) |
| Thm 4 | **packing criterion**: m disjoint blocks leaving h points uncovered and r > 1+λ(m+h-1), or m >= 2 and r >= 1+λ(m+h-1), imply γ_i = b | proof below |
| Cor 4.1 | γ_i = b for designs with a parallel class (so affine planes: q(q+1)), for k = 2 and for k = v-1 (all λ), the point-line designs of PG(n,q) for n >= 3 and of AG(n,q), Hermitian unitals, every STS(13) and every STS(15) | proof below |
| Thm 5 | for each k there is v0(k) such that **every** 2-(v,k,λ) design with v >= v0(k) has γ_i = b (any λ, repeated blocks allowed) | proof below, relies on Pippenger–Spencer |
| Thm 6 | **prime criterion**: if a prime l divides λ but not r, every play has at most b moves, so γ_gr = γ_i = b | proof below |
| Thm 7 | every symmetric design with v >= 4 and 2k >= v+1 has γ_gr = γ_i = v | proof below |
| Prop 8 | two of the three 2-(16,6,2) biplanes have γ_gr = 16 although no matrix with their closed-neighbourhood pattern has rank 16 over any field | computer search plus proof below |

The Fano plane (γ_i = 8 = b+1) remains the only design known with γ_i != b.

**Conjecture (C).** γ_i(H(D)) = b for every 2-design D with 2 <= k < v other than the Fano plane.

What is already claimed elsewhere (details in the last section): the symmetric case of (C) for λ >= 2 (FlareZ123/sniper, 4 December 2026, not peer reviewed); affine resolvable designs and affine planes (same repository, 4 December); the rank bound in Lemma 2 (Barioli et al. 2009; Lin 2019). This file adds the non-symmetric results (Theorems 4-6 and their corollaries) and the bounds on **every** play (γ_gr, Theorems 6-7, Proposition 8).

## 1. Setting

The game: while some vertex is undominated, Dominator indicates an undominated vertex z and Staller selects a vertex of N[z]. Every selection dominates a new vertex (the indicated one). A sequence y_1, ..., y_L is a legal play exactly when each N[y_i] contains a vertex outside N[y_1] ∪ ... ∪ N[y_{i-1}]. So the longest legal play is the Grundy domination number (Brešar, Gologranc, Milanič, Rall, Rizzi 2014), and γ_i <= γ_gr (Brešar, Bujtás, Iršič, Rall, Tuza 2024, Proposition 3.1).

Blocks are counted with multiplicity: a repeated block gives several block vertices. For a point p, a_p ∈ {0,1}^b marks the blocks through p; e_B is the unit vector of block B. Counting gives r(k-1) = λ(v-1), and a_p · a_q = λ for points p != q. Fisher's inequality gives b >= v.

## 2. Bounds for every design

**Lemma 1 (lower bound).** γ_i >= b. If Staller always selects a block (the indicated block itself, or any block through the indicated point), no point is ever selected. A block is then dominated only when it is selected, so all b blocks are selected.

**Lemma 2 (rank bound; Barioli et al. 2009, Observation 4.1; Lin 2019, Theorem 3.1).** Over any field, let u_x, w_y (x, y vertices) be vectors with u_x · w_y != 0 exactly when x ∈ N[y]. From a position whose set of undominated vertices is U, every continuation has at most dim span{u_x : x ∈ U} moves.
Proof. Let x_i be the vertex indicated and y_i the vertex selected at move i of the continuation. Then u_{x_i} · w_{y_i} != 0, and for j < i, x_i was undominated after y_j was selected, so x_i ∉ N[y_j] and u_{x_i} · w_{y_j} = 0. The matrix (u_{x_i} · w_{y_j}) is triangular with a nonzero diagonal, so the rows u_{x_i} are independent. All x_i lie in U. ∎

**Theorem 3.** b <= γ_i <= γ_gr <= b+1.
Proof. In R^{b+1} put u_p = (a_p, 1), w_p = (a_p, -λ) for points and u_B = w_B = (e_B, 0) for blocks. For points p != q, u_p · w_q = λ - λ = 0. Also u_p · w_p = r - λ > 0 (as k < v), u_p · w_B = u_B · w_p = [p ∈ B], and u_B · w_{B'} = [B = B']. Lemma 2 at the start gives γ_gr <= b+1, and Lemma 1 gives the rest. ∎

## 3. The packing criterion

**Theorem 4.** Let C = {C_1, ..., C_m} be m >= 1 pairwise disjoint blocks, and let h = v - km be the number of points they leave uncovered. If
 (a) r > 1 + λ(m+h-1), or
 (b) m >= 2 and r >= 1 + λ(m+h-1),
then γ_i = b.

Proof. Opening. Dominator indicates C_1, ..., C_m in turn. Each is undominated when indicated: every earlier selection is a different block (blocks are not adjacent) or a point of a different, disjoint C_j. Dominator then indicates the uncovered points one by one, skipping those already dominated. In this second phase let j and t be the numbers of point and block replies, so j + t <= h. A block selected in the second phase contains an uncovered point, so it is not in C. The opening has d = m + j + t moves, and the number s of selected points satisfies s <= m + j. If the game ends during the opening, it lasted at most m + h <= v <= b moves.

After the opening every C_i is dominated (it or one of its points was selected) and every uncovered point is dominated. So every undominated point lies in exactly one C_i, and every undominated block is outside C. Use the vectors of Theorem 3 and put z = (1_C, -1), where 1_C marks the blocks of C. Then z is orthogonal to u_x for every undominated x: for a point, u_x · z = (number of C_i containing x) - 1 = 0, and for a block outside C it is 0. The vectors w_y of the selected vertices y are also orthogonal to all undominated u_x, since x ∉ N[y].

Claim: the d vectors w_y (y selected) and z are linearly independent. Then the undominated u_x span at most (b+1) - (d+1) = b - d dimensions, Lemma 2 bounds the rest of the game by b - d moves, and the total is at most b. Lemma 1 gives equality.

Take a relation Σ α_p w_p + Σ β_B (e_B, 0) + γ z = 0 over the selected points p and selected blocks B. For a selected point p, call a block c through p *free* if c ∉ C, c contains no other selected point, and c is not selected. At the coordinate of a free block only w_p is nonzero, so α_p = 0. Through p there are at most one block of C, at most λ(s-1) blocks containing another selected point, and at most t selected blocks outside C.

Case (a). 1 + λ(s-1) + t <= 1 + λ(m+j+t-1) <= 1 + λ(m+h-1) < r, so every selected point has a free block and all α_p = 0. The last coordinate gives γ = 0, and the β_B vanish because the selected blocks are distinct unit vectors.

Case (b), m >= 2 and r >= 1 + λ(m+h-1).
- A selected uncovered point lies in no block of C, so at most λ(s-1) + t <= λ(m+h-1) < r blocks through it are excluded. It has a free block and its α is 0.
- If some reply in the first phase was a block, then s <= m + j - 1. For a selected point inside the packing at most 1 + λ(m+j-2) + t <= 1 + λ(m+h-2) < r blocks are excluded, so its α is 0. Finish as in case (a).
- Otherwise every first-phase reply was a point p_i ∈ C_i. At the coordinate of C_i (not selected), only w_{p_i} and z are nonzero, since the C_j are disjoint and the uncovered points already have α = 0. So α_{p_i} = -γ. The last coordinate gives -λ Σ α_{p_i} - γ = (λm - 1)γ = 0, hence γ = 0 because λm >= 2, and then everything vanishes. ∎

Case (b) with m = 1 genuinely fails: see Section 7 (Fano).

**Corollary 4.1.**
1. *Parallel class* (h = 0, m = v/k >= 2): r = λ(km-1)/(k-1) = λm + λ(m-1)/(k-1) > λm >= 1 + λ(m-1). So γ_i = b. Affine planes of order q give γ_i = q(q+1).
2. *One uncovered point* (h = 1): the condition (a) is λm > k-1.
3. *k = 2* (all λ, repeated edges allowed). For even v use a perfect matching. For odd v >= 5, m = (v-1)/2 and h = 1 with λm >= 2 > 1. For v = 3 and λ >= 2, m = h = 1 and r = 2λ > 1 + λ. The triangle (v = 3, λ = 1) is checked directly: γ_i = 3 = b.
4. *k = v-1*. Comparing pair counts b - a_i - a_j shows every point complement occurs with the same multiplicity a. So λ = (v-2)a and r = (v-1)a. With one block (m = h = 1), condition (a) is a > 1. If a = 1, Theorem 6 applies with any prime factor of v-2 (v >= 4); v = 3 is item 3.
5. *Point-line designs of PG(n,q), n >= 3.* Odd n: a line spread is a parallel class. Even n: a partial line spread leaves h = q^2 points (split V = U ⊕ W with dim U = 2 and use the graphs of multiplication maps of F_{q^{dim W}}; recurse), and r - m - q^2 = (v - q - 1 - q^4)/(q(q+1)) > 0. (Partial spreads: Beutelspacher 1975.) Affine spaces AG(n,q): the lines in one direction form a parallel class.
6. *Hermitian unitals* 2-(q^3+1, q+1, 1): take a point P off the unital. The q^2 - q secants through P and the polar line of P (a secant, meeting the unital in the tangency points from P) partition the unital, giving a parallel class. (See Dover, arXiv 1702.01297.)
7. *Small Steiner triple systems.* Both STS(13) have 4 disjoint blocks with h = 1, so (a) holds. Of the 80 STS(15), 70 have a parallel class. The other ten (numbers 14, 16, 24, 26, 29, 35, 40, 52, 59, 62 in the Nagy–Vojtěchovský list from Colbourn–Rosa) have maximum packings of 4 blocks with h = 3, and r = 7 = 1 + (4+3-1) is the equality case (b). (`checks/designs/sts.py`; for these ten, `sts15_equality.py` also replays every Staller reply in the opening, 916,480 openings, and confirms the independence claim each time.)

## 4. All large designs of fixed block size

**Theorem 5.** For each k >= 2 there is v0(k) such that every 2-(v,k,λ) design with v >= v0(k) has γ_i = b, for every λ, repeated blocks allowed.

Proof. By Theorem 4(a) it suffices to find a packing with r/λ - (m+h-1) > 1/λ, and since λ >= 1, with r/λ - (m+h-1) > 1.
For each distinct underlying block B of multiplicity a_B, keep B independently with probability a_B/λ (at most 1, since every pair of B lies on all a_B copies). The kept blocks form a simple k-uniform hypergraph J. Each point has expected degree μ = r/λ = (v-1)/(k-1), and each pair has expected codegree exactly 1. By Chernoff bounds and the union bound, with positive probability (for v large in terms of k only) every degree is within μ^{2/3} of μ and every codegree is at most ⌈log v⌉ = o(μ). By the Pippenger–Spencer theorem (JCTA 51 (1989) 24-42), J has a proper edge colouring with (1+o(1))μ colours. J has (1+o(1))vμ/k edges, so some colour class is a matching of (1-o(1))v/k blocks. Thus m = (1-o(1))v/k and h = o(v), and
 r/λ - (m+h-1) >= (v-1)/(k-1) - v/k - o(v) = v/(k(k-1)) - o(v) > 1
for v large. All o(1) terms depend only on v and k, which gives a threshold v0(k) uniform in λ. ∎
Status: referee-checked by one AI model; the step that needs the most care from a human reader is the exact form of Pippenger–Spencer used.

## 5. The prime criterion

**Theorem 6.** If a prime l divides λ but not r, then every legal play has at most b moves. So γ_gr = γ_i = b.
Proof. Work over F_l. Let A be the v × b incidence matrix. Then A A^T = (r-λ)I + λJ = rI in F_l. The matrix
 M = [[rI, A], [A^T, I]] = [A; I] · [A^T, I]
is nonzero exactly on the closed-neighbourhood pattern of H(D): points have diagonal r != 0, distinct points 0, flags 1, and blocks I. It has rank b, because its block-block part is I and it factors through dimension b. Lemma 2 (rows of [A; I] and columns of [A^T, I]) bounds every play by b; Lemma 1 gives equality. ∎
Examples: point-hyperplane designs of PG(n,q) for n >= 3 (r = qλ + 1); Hadamard designs 2-(4t-1, 2t-1, t-1) for t >= 3 (r = 2λ + 1); biplanes with odd k; the 2-(6,3,2) design; AG(3,2) planes (λ = 3, r = 7).

## 6. Dense symmetric designs

**Theorem 7.** If D is a symmetric 2-(v,k,λ) design (b = v, r = k) with v >= 4 and 2k >= v+1, then every legal play has at most v moves. So γ_gr = γ_i = v.

The hypothesis v >= 4 is needed: the triangle 2-(3,2,1) has incidence graph C_6, whose longest play is 4 > 3.

Proof. Each vertex has k neighbours, and every move dominates a new vertex. A play that only ever selects points (or only blocks) has at most v moves. Since A^T A = (k-λ)I + λJ, the dual of D is again a symmetric 2-(v,k,λ) design, so we may assume the play begins with s >= 1 point selections S and then a first block selection B.
- s >= 2. Put a = |B ∩ S|. After these s+1 moves the dominated vertices are S, the blocks N(S) through points of S, the k - a points of B outside S, and B itself if B ∉ N(S). If a <= k - λ: two points of S lie on 2k - λ blocks together, so |N(S)| + k - a >= 2k - λ + λ = 2k >= v+1. If a > k - λ: every other block meets B in λ points and so meets B ∩ S; B meets S too; hence |N(S)| = v. As B was a legal selection it dominated a new point, so a < k and again |N(S)| + k - a >= v+1. Either way at least s + v + 1 vertices are dominated after s+1 moves, at most v - s - 1 remain, and the play has at most v moves.
- s = 1 (point p, then block B). If p ∉ B, then 2k+2 vertices are dominated after 2 moves and the play has at most 2 + 2v - 2k - 2 <= v - 1 moves. If p ∈ B, 2k vertices are dominated, which suffices when 2k >= v+2. Remaining case: 2k = v+1 and p ∈ B. Then λ(v-1) = k(k-1) gives λ = k/2. As v = 2k-1 >= 4 and k is even, k >= 4 and k - λ >= 2. Any third move dominates at least two new vertices: a new point lies on k - λ >= 2 blocks not through p, all undominated; a new block meets B in λ points and has k - λ >= 2 points outside B, all undominated. So after 3 moves at most v - 3 vertices remain, and the play has at most v moves. ∎

Every symmetric design or its complement satisfies 2k >= v+1 (2k = v would force 2k-1 to divide k(k-1), so k = 1). So Theorem 7 covers one member of every complementary pair, including all Hadamard complements 2-(4t-1, 2t, t), t >= 2.

## 7. Biplanes on 16 points, and why the Fano plane is different

**Proposition 8.** Let D be the second or third 2-(16,6,2) biplane (automorphism groups of order 768 and 384; `checks/designs/data/biplanes16.json`). Then
 (i) every legal play has at most 16 moves, so γ_gr = γ_i = 16 (exhaustive computer search, `plus_one.cpp`);
 (ii) no matrix over any field that is nonzero exactly on the closed-neighbourhood pattern of H(D) has rank 16. Rank 17 is attained over R (Theorem 3).
So the rank method of Lemma 2 cannot prove (i). This is a strict gap between γ_gr and the minimum rank for an explicit incidence graph. Note that the minimum rank over each single field can be larger than 17: over F_2 the pattern forces I + adjacency, of rank 32.

Proof of (ii). Normalise the block-block diagonal to I by column scaling. Then rank 16 means the point-block part X and the block-point part Y satisfy X Y^T = D, an invertible diagonal matrix. Scale the point rows so that X Y^T = I; as the matrices are square, also Y^T X = I. Two points p, q lie on exactly two common blocks a, b, and two blocks meet in exactly two points. So x_pa y_qa = -x_pb y_qb and y_pa x_pb = -y_qa x_qb. Multiplying and cancelling gives c_pa = c_qb, where c_f = x_f y_f is the product on the flag f. So c is constant on the components of the graph that joins opposite flags of these rectangles.
- Characteristic 2: in both biplanes every point has an even number of flags in each component (2,2,2 and 4,2). So Σ_{a ∋ p} c_pa = 0, contradicting X Y^T = I.
- Other characteristics: the rectangle equations, read multiplicatively, admit an integer combination in which every variable cancels and the right-hand side is (-1)^odd. This proves 1 = -1. The combination is computed and rechecked by `biplane_obstruction.py`; the first biplane has no such obstruction.
Related: Adriaensen, Bamberg and Williford (arXiv 2611.17855, Proposition 2.12) rule out a single symmetric ±1 weighing signing for two of these biplanes. Barioli et al. (2009, Examples 4.3-4.4) give strict triangle-number gaps for other zero-nonzero patterns.

**The Fano plane.** Its blocks meet pairwise, so a packing has m = 1 and h = 4, and r = 3 < 5. Case (b) of Theorem 4 needs m >= 2, and the failure is real: indicate B = {0,1,3}, let Staller select point 0, then the two other blocks T_1, T_2 through 0 when the uncovered points are indicated. Then w_0 = z + w_{T_1} + w_{T_2}, and the extra rank drop is lost. λ = 1 has no prime factor, so Theorem 6 does not apply either. Exact value: γ_i = 8 = b+1.
More generally, for λ = 1 no rank-b matrix exists at all (each off-diagonal entry of X Y^T is a single nonzero product). In every Steiner system we computed (the edge sets of K_3 to K_6, AG(2,2), AG(2,3), Fano, PG(2,3)), the longest play is b+1. This fits Theorem 17 of Bacsó, Brešar, Kuenzel and Rall (2023). So for Steiner systems, γ_i = b needs a Dominator strategy and cannot come from a rank bound alone.

## 8. Computations

`checks/designs/run_all.sh` (a few seconds; `FULL=1` adds the 5-minute STS(15) check) rebuilds every design below from its construction, checks the 2-design property, and computes:

| design | b | γ_i | longest play | covered by |
|---|---|---|---|---|
| K_3 edges 2-(3,2,1) | 3 | 3 | 4 | Cor 4.1(3) |
| 2-(4,3,2) | 4 | 4 | 4 | Thm 6, Thm 7 |
| K_4 edges = AG(2,2) | 6 | 6 | 7 | Cor 4.1 |
| 2-(5,4,3) | 5 | 5 | 5 | Thm 6, Thm 7 |
| K_5 edges | 10 | 10 | 11 | Cor 4.1(3) |
| all triples on 5 points 2-(5,3,3) | 10 | 10 | 10 | (none of 4, 6, 7; exact value only) |
| K_6 edges | 15 | 15 | 16 | Cor 4.1(1) |
| 2-(6,3,2) | 10 | 10 | 10 | Thm 6 |
| all triples on 6 points 2-(6,3,4) | 20 | 20 | 20 | Cor 4.1(1) |
| Fano 2-(7,3,1) | 7 | **8** | 8 | exception |
| Fano complement 2-(7,4,2) | 7 | 7 | 7 | Thm 7 |
| two disjoint Fano planes 2-(7,3,2) | 14 | 14 | 14 | Thm 4 |
| Fano plane twice (repeated blocks) | 14 | 14 | 14 | (exact value only) |
| AG(3,2) planes 2-(8,4,3) | 14 | 14 | 14 | Cor 4.1(1), Thm 6 |
| AG(2,3) | 12 | 12 | 13 | Cor 4.1(1) |
| biplane 2-(11,5,2) | 11 | 11 | 11 | Thm 6 |
| its complement 2-(11,6,3) | 11 | 11 | 11 | Thm 7 |
| PG(2,3) | 13 | 13 | 14 | PROOF.md |
| PG(2,3) complement 2-(13,9,6) | 13 | 13 | 13 | Thm 7 |
| PG(3,2) planes complement 2-(15,8,4) | 15 | 15 (by Thm 7) | 15 | Thm 7 |
| the three 2-(16,6,2) biplanes | 16 | 16 (from the longest play) | 16 | Thm 6 does not apply (2 divides 6); Prop 8 |

Independent recomputations: the values for the Fano plane, PG(2,3), 2-(6,3,2), the 11-point biplane and the Fano complement were also reproduced by a separately written C++ solver (by GPT-6.2), with no disagreement.

## 9. Credit and parallel work (dates UTC)

- The game: Brešar, Bujtás, Iršič, Rall, Tuza, *Indicated domination game*, Discrete Math. 347 (2024) 114060, arXiv 2310.14647. Grundy domination: Brešar, Gologranc, Milanič, Rall, Rizzi, Discrete Math. 336 (2014) 22-36.
- The question for projective planes: Yu, Romaniello, Liu, Hao, *The Heawood graph and the indicated domination game*, arXiv 2611.38026 (24 Nov 2026), Proposition 4.1 and Question 5.3.
- Rank bounds: Barioli, Fallat, Hall, Hershkowitz, Hogben, van der Holst, Shader, Electron. J. Linear Algebra 18 (2009) 126-145, §4.1; Lin, *Zero forcing number, Grundy domination number, and their variants*, Linear Algebra Appl. (2019), arXiv 1706.00798, Theorem 3.1.
- Grundy domination = independence number: Bacsó, Brešar, Kuenzel, Rall, Discrete Optim. 48 (2023) 100777, arXiv 2212.01335.
- Projective planes: this repository, first commit 7d1942c (1 Dec 2026, 19:01 UTC), all planes of order q >= 3; L. Eriksson, lluiseriksson/frontier-knowledge-hub commit 9d0d33e (1 Dec 2026, 16:17 UTC), order 3; FlareZ123/sniper commit 585539d (4 Dec 2026, 22:04 UTC), a different proof for all planes.
- **Symmetric designs**: FlareZ123/sniper commit 60e2483 (4 Dec 2026, 22:32 UTC), Theorem A: γ_i = v for every symmetric design with λ >= 2. With the projective planes this makes the Fano plane the only symmetric exception. Theorems 6-7 and Proposition 8 here bound every play (γ_gr), which is stronger, but their γ_i consequences for symmetric designs are covered by that claim.
- **Affine resolvable designs**: FlareZ123/sniper commit 1480661 (4 Dec 2026, 23:18 UTC): γ_i = b for affine resolvable designs and saturated orthogonal partitions, including affine planes. Theorem 4 needs only one packing in an arbitrary 2-design.
- Weighing signings of biplanes: Adriaensen, Bamberg, Williford, arXiv 2611.17855 (13 Nov 2026).
- Inputs: Pippenger and Spencer, JCTA 51 (1989) 24-42; Beutelspacher, Math. Z. 145 (1975) 211-229; Dover, arXiv 1702.01297; Mathon, Phelps, Rosa, Ars Combin. 15 (1983) 3-110 and the Nagy–Vojtěchovský LOOPS catalogue (STS data); the 16-point biplane block lists are from the German Wikipedia article "(16,6,2)-Blockplan", checked by `biplane_classes.py`.

The sniper results were not examined in detail by us. A literature search on 8 December 2026 (arXiv, Semantic Scholar, OpenAlex, GitHub, MathOverflow, Math StackExchange, Zenodo, OSF, ResearchGate) found no earlier statement of Theorems 4-7 or Proposition 8. Papers citing arXiv 2611.38026 were not yet indexed.
