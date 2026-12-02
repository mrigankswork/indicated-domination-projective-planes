# The indicated domination number of the incidence graph of a projective plane (answer to Question 5.3 of arXiv:2611.38026v1)

Version 1.3, 2 December 2026 (text of the proof unchanged since 1.2). Found and written with AI assistance (Claude, Anthropic); reviewed by a second Claude instance and by Google Gemini. Not peer reviewed, not read by a human expert. Sections 1-4 (q >= 4) are formalised in Lean 4 (folder `lean/`); q = 3 is not.

**Theorem.** Let P be a projective plane of order q >= 2, v = q^2+q+1, H its incidence graph (2v vertices). Then gamma_i(H) = v if q >= 3, and gamma_i(H) = v+1 = 8 if q = 2.

So the plane of order 2 is the only one with gamma_i = q^2+q+2 (for q >= 4 by the proof below, for q = 3 by a finite computation). The case q = 2 and the bounds v <= gamma_i <= v+1 for all q are in the paper (Theorem 2.2; Proposition 4.1, stated there for every projective plane). New here: gamma_i <= v for q >= 3. Sections 1-4 prove it for q >= 4 by hand, for every plane (Desarguesian or not). The plane of order 3 is unique and is done by a finite computation (Section 5).

Lower bound (for completeness): if Staller always selects a point (the indicated point, or any point of the indicated line), no line is ever selected, so every point must be selected: v moves.

Game: while some vertex is undominated, Dominator indicates an undominated vertex z and Staller selects a vertex of N[z]. gamma_i is the number of moves when Dominator minimises and Staller maximises.

## 1. Notation and the counting identity
Position: S = selected points, T = selected lines, s = |S|, t = |T|.
U, W = undominated points, undominated lines. R = points that are dominated but not selected, R* = lines that are dominated but not selected.
A point outside S is dominated iff it lies on a line of T; dually for lines. So a line of W contains no point of S, a point of U lies on no line of T.
 a = number of points of S on no line of T;  b = number of lines of T containing no point of S.
 For a set S of points, K(S) = sum over the lines L with k = |L ∩ S| >= 1 of C(k-1, 2); dually K(T), over the points on k >= 1 lines of T. K = K(S) + K(T). So K(S) = 0 iff no three points of S are collinear, K(T) = 0 iff no three lines of T are concurrent.
 tau_j = (q-j)(q-j+1)/2 for j >= 0: non-negative, zero only for j = q, q+1, and tau_j - tau_{j+1} = q-j.
 **e = q^2 + q - |R| - |R*|.**

(1.1) |R| + |R*| never decreases, so e never increases. Let Staller select y in N[z], z the indicated vertex. At most y itself leaves R ∪ R*. If y = z, then y was undominated and nothing leaves. If y != z, then z becomes dominated and is not selected, so z enters. (z was undominated before, so every move dominates a new vertex and selects a vertex that was not selected before; the game ends.)
(1.2) At the end U = W = ∅, so 2v = s + t + |R| + |R*| and the number of moves is s + t = 2v - (q^2+q-e) = v + 1 + e. Hence **if e < 0 at any time, the game ends within v moves, however it continues.**
(1.3) **e = tau_s + tau_t - K - a - b.** Proof: with k_L = |L ∩ S|, sum k_L = s(q+1) and sum C(k_L,2) = C(s,2); as 1 = k - C(k,2) + C(k-1,2) for k >= 1 and lines with k_L = 0 contribute nothing to either sum, the number of lines meeting S is s(q+1) - C(s,2) + K(S). R* consists of the lines that meet S or belong to T, minus T, so |R*| = s(q+1) - C(s,2) + K(S) + b - t. Dually |R| = t(q+1) - C(t,2) + K(T) + a - s. Subtract from q^2+q; tau_j = (q^2+q)/2 - jq + C(j,2). ∎

## 2. Two one-sided strategies
**Lemma 1 (points only).** If t <= q-1, |R| >= t and K + b > tau_s, then Dominator can end the game within v moves in total.
Proof. By (1.3) the last condition is e + a < tau_t. Dominator indicates a point u ∈ U that lies on a line of W, as long as there is one (each move dominates a new vertex, so this stops). We show that either e < 0 occurs (done by (1.2)) or the three conditions t <= q-1, |R| >= t, e + a < tau_t persist.
- Staller selects u. T and R do not change. u is on no line of T, so a grows by 1. The lines of W through u, at least one, move to R*, so e falls by at least 1. So e + a does not grow.
- Staller selects a line M through u (M ∉ T). Put m = |M ∩ U| >= 1. Then |R| grows by m >= 1, t by 1. If M ∈ R* it leaves R*, so e falls by m-1; if M ∈ W, e falls by m. Let h = number of points of S on M that were on no line of T; a falls by h. Every point of M outside U is on a line of T (at most t such points, as M ∉ T) or is one of those h points, so m >= q+1-t-h. Hence e + a falls by at least m-1+h >= q-t = tau_t - tau_{t+1}, so the new value is < tau_{t+1}. If t+1 = q this says e + a < 0, so e < 0. Otherwise t+1 <= q-1.
The process stops when no point of U lies on a line of W. If W = ∅, every further move dominates a new point of U, so at most |U| moves follow and the total is at most s + t + |U| = v - |R| + t <= v. If W ≠ ∅, take L ∈ W: it has no point of U and none of S, so its q+1 points are in R and lie on lines of T. L ∉ T, so each line of T meets L in one point, and t >= q+1, a contradiction. ∎
**Lemma 1\* (lines only, the dual).** If s <= q-1, |R*| >= s and K + a > tau_t, then Dominator can end the game within v moves in total. (Invariant: e + b < tau_s. Dominator indicates a line of W that meets U.) Nothing is assumed about t here, or about s in Lemma 1; Section 4 uses Lemma 1* with t = q+1.

Size conditions. |R*| >= s holds when (i) s <= q-1 and t <= q, because for 1 <= s <= q-1: |R*| >= s(q+1) - C(s,2) - t >= s + [sq - C(s,2) - q] and sq - C(s,2) >= q (equality at s = 1, and the left side increases on 1 <= s <= q); s = 0 is trivial. (ii) if 2 <= s <= q-1 and t = q+1, because |R*| >= s + [sq - C(s,2) - (q+1)] and sq - C(s,2) >= 2q-1 >= q+1.

## 3. A dual arc of q lines
**Lemma 2.** Let q >= 4 and let T be a set of q lines, no three concurrent. At most two lines M ∉ T have the property that T ∪ {M} has no three concurrent lines; each such M has exactly one point on no line of T.
Proof. Each line of T meets the q-1 others in q-1 different points, so it has exactly two "simple" points (on no other line of T). Such an M meets every line of T in a simple point, in q different points, which gives the last claim. Suppose there are three such lines. On each line of T two of them pass through the same simple point, so they meet there. Three lines have at most three pairwise intersection points, and a simple point lies on one line of T only, so q = |T| <= 3. ∎

## 4. Proof for q >= 4
Dominator indicates arbitrary undominated vertices until, for the first time, max(s, t) = q (if the game has ended by then, it had at most 2q-1 < v moves). The incidence graph of P is also that of the dual plane, with points and lines exchanged, and the claim concerns all planes; so let t = q and s <= q-1. Then tau_t = 0. From here only Lemma 1* is needed (Lemma 1 is its dual, proved above).
(a) If K + a >= 1, Lemma 1* applies (size condition (i)).
(b) Let K = a = 0. Then T is a dual arc as in Lemma 2, all points of S are on lines of T, and |U| = v - (q(q+1) - C(q,2)) = (q^2-q+2)/2 >= 7. So there is a point u ∈ U on none of the (at most two) lines M of Lemma 2, because each of those has only one point outside the lines of T. Dominator indicates u.
 - Staller selects a line M through u. Then T ∪ {M} has three concurrent lines, so K >= 1 > 0 = tau_{q+1}, and s <= q-1. Lemma 1* applies; |R*| >= s: for s >= 2 by (ii); for s = 1, K(T) = 0 gives at most two lines of T through the point of S, so at most 3 of its q+1 lines are in T ∪ {M}, and |R*| >= q-2 >= 2 > s; s = 0 trivial.
 - Staller selects u and s+1 <= q-1. Then a = 1 > 0 = tau_q, and Lemma 1* applies by (i).
 - Staller selects u and s+1 = q. Before the move e = tau_{q-1} + tau_q - b = 1 - b <= 1. The point u is on no line of T, at most s = q-1 of its q+1 lines meet S, so at least two lines of W pass through u and move to R*. So e <= -1 after the move, and (1.2) applies.
In all cases the game ends within v moves. ∎

Remark (why the proof does not cover q = 2, 3). The choice of u in (b) fails: for q = 3 each of the four points of U lies on exactly one extending line, for q = 2 both points of U lie on extending lines (and there the value really is v+1).

## 5. q = 3
The plane of order 3 is unique (classical; checked again by `checks/unique3.py`), so one finite computation suffices. The set X of dominated vertices is a sufficient state: if z is not in X, then no vertex of N[z] was selected, so the legal replies to z and the next set X ∪ N[y] depend on X only. Three checks, all in `checks/`:
1. `dp.c`: the value for all 2^26 sets X, f(X) = 1 + min over z not in X of max over y in N[z] of f(X ∪ N[y]); f(empty set) = 13 (and 8 for q = 2).
2. `q3_certificate.json`: an explicit winning strategy for Dominator (989 positions: X and the number of moves left -> the vertex to indicate), checked by the short independent program `check_q3.py`, which first checks the axioms of the plane {l, l+1, l+3, l+9} mod 13.
3. `q3_exits.py`: the strategy of Section 4 also works for q = 3 in a longer form. Every position with t = 3, s <= 2, K = a = 0 (10,764 of them, no symmetry used) is won within at most four further moves, each branch ending with e < 0 or with the hypotheses of Lemma 1 or 1* (exhaustive, exact integers). Cases with K + a >= 1 are covered by Lemma 1* as in Section 4.
The value 13 for q = 3 was announced earlier by others: repository lluiseriksson/frontier-knowledge-hub, commit 9d0d33e, 1 December 2026, 16:17 UTC (not examined by us).

## 6. Computer checks of Sections 1-4 (not part of the proof)
`checks/check.py`: identity (1.3), monotonicity (1.1), Lemma 2 and all case conditions asserted at every position of thousands of games against four Staller policies, on PG(2,q), q = 4, 5, 7, 8, 9, and the Hall plane of order 9; no game longer than v. `checks/exh.cpp`: for q = 4 and q = 5 the strategy of Section 4 (free choices: lowest index) was played against every Staller reply; 218,050 and 9,389,762 positions; every line of play reaches e < 0. The Claude referee's own program (q = 4): all 4-sets of lines x all sets of at most 3 points, every Staller reply and every Dominator choice the strategy allows, 1,898,844 positions, no violation.
