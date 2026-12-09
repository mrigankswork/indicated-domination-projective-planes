# The singleton lemma (pruning rule shared by both searches)

Claude, 2026-12-09. Self-contained: no code is needed to read or check it. Unrefereed.

**Why it matters.** Both exhaustive searches for a legal play of length b+1 (Sol's `sol/search_b_plus_one.py`,
Claude's `checks/claude_rank_search.c` with `--sing`) use this rule. It is the only ingredient they share,
so if it were false, both triplane results could be wrong in the same way. Everything else differs:
Sol prunes with |U| < t, Claude with a rank bound and inclusion-minimal footprints.

## Setting

G is any finite simple graph with vertex set V, and N[y] = {y} ∪ (neighbours of y) is the closed neighbourhood.

A **legal sequence** is a sequence z_1, ..., z_m of vertices such that for each i,
N[z_i] contains a vertex that is not in N[z_1] ∪ ... ∪ N[z_{i-1}].

Fix a set U ⊆ V (think of it as "the vertices not yet dominated"). A **legal continuation from U** is a sequence
z_1, ..., z_m with the following property. Put U_0 = U and U_i = U_{i-1} \ N[z_i]. Then every **footprint**
F_i := N[z_i] ∩ U_{i-1} is nonempty. Let f(U) be the largest m for which a legal continuation from U exists.
(f(U) is finite: each move removes at least one vertex of U, so m <= |U|.)

**Fact 0 (why U is the whole state).** Let P be a legal sequence, and let U be the set of vertices outside the union
of the N[p] for p in P. Then P followed by S is a legal sequence exactly when S is a legal continuation from U.
The condition on each later move z is that N[z] has a vertex outside all earlier closed neighbourhoods. Restricted
to the moves after P, this says exactly that the footprint of z is nonempty.
Repeated vertices need no separate rule: once z has been played, N[z] lies inside the dominated set, so playing z
again would have an empty footprint.

Consequently the longest legal sequence of G has length f(V). A search may decide "is a play of length L
possible?" by asking whether f(V) >= L.

## Lemma (singleton rule)

Let U ⊆ V, and suppose a vertex y satisfies N[y] ∩ U = {x} for a single vertex x. Then

  f(U) = 1 + f(U \ {x}).

So, when the search is at U and some move has a one-vertex footprint {x}, playing that move and recursing on
U \ {x} loses nothing. Any such y may be chosen, and no other move needs to be tried at U.

## Proof

1. **(f(U) >= 1 + f(U \ {x})).** The one-move sequence (y) is a legal continuation from U with footprint {x},
   and U \ N[y] = U \ {x}. Placing y in front of a longest continuation from U \ {x} gives, by the definition, a
   legal continuation from U of length 1 + f(U \ {x}).

2. For the reverse inequality, let S = (z_1, ..., z_m) be a legal continuation from U with m = f(U). Let U_i and
   F_i be as in the setting.

3. **The footprints are pairwise disjoint subsets of U.** F_i ⊆ U_{i-1} ⊆ U. For l < i, F_l ⊆ N[z_l], and U_{i-1}
   contains no vertex of N[z_l]. So F_i ∩ F_l = ∅.

4. By step 3, **at most one index j has x ∈ F_j.**

5. **If y itself occurs in S, say y = z_j, then F_j = {x}.** Indeed F_j = N[y] ∩ U_{j-1} ⊆ N[y] ∩ U = {x}, and
   F_j ≠ ∅. So y can only occur at the index j of step 4.

6. **Define S'.** If some j has F_j = {x}, let S' be S with z_j deleted. Otherwise let S' = S. By step 5, y does
   not occur in S'. In both cases |S'| >= m - 1.

7. **Claim: T = (y, S') is a legal continuation from U.** The first move y has footprint N[y] ∩ U = {x} ≠ ∅,
   and after it the undominated set is U \ {x}. Now take any move z_i of S' and let F'_i be its footprint in T:

   F'_i = U ∩ N[z_i] minus ( {x} ∪ the union of N[z_l] over the indices l < i kept in S' ).

   Compare it with F_i = U ∩ N[z_i] minus (the union of N[z_l] over all l < i).
   - If no index was deleted, or the deleted index j is not smaller than i, the two unions are the same, so
     F'_i = F_i \ {x}.
   - If j < i was deleted, the T-version lacks N[z_j] but contains {x}. Inside U, N[z_j] contributes only
     F_j = {x} beyond the earlier N[z_l], l < j (by definition of F_j). So the two unions agree inside U, and
     again F'_i = F_i \ {x}.

8. **Every F'_i is nonempty.** For i ≠ j (or when no j exists), x ∉ F_i by step 4, so F'_i = F_i ≠ ∅. If j exists
   and was kept, then F_j ≠ {x}, so F_j has a vertex other than x, and F'_j = F_j \ {x} ≠ ∅. This proves the
   claim in step 7.

9. **Conclusion.** T is a legal continuation from U that starts with y, so S' is a legal continuation from
   U \ N[y] = U \ {x}. Hence f(U \ {x}) >= |S'| >= m - 1 = f(U) - 1, that is f(U) <= 1 + f(U \ {x}).
   With step 1, f(U) = 1 + f(U \ {x}). ∎

**Use in the searches.** To decide whether t more moves are possible from U (t >= 1): if some y has a one-vertex
footprint {x}, the answer equals the answer for (U \ {x}, t - 1). This is exactly the rule both searches apply.
Steps 3-4 (disjoint footprints) and step 7 (only x changes) carry the whole proof. Neither uses any property of
designs, so the lemma holds for every finite graph.

## Worked example: K_4 (all edges of K_4, the 2-(4,2,1) design, b = 6)

Points p0, p1, p2, p3. Blocks (edges): B0 = {0,1}, B1 = {0,2}, B2 = {0,3}, B3 = {1,2}, B4 = {1,3}, B5 = {2,3}.
In H = H(D), N[p_a] = {p_a} ∪ {edges at a} and N[B] = {B} ∪ {its two endpoints}.

- Play p1 first. It dominates p1, B0, B3, B4. Undominated: U = {p0, p2, p3, B1, B2, B5}.
- **Singleton:** N[B4] ∩ U = {p1, p3, B4} ∩ U = {p3}. So y = B4, x = p3.
- A longest continuation from U (found by exhaustive search; 1 + 6 = 7 = b + 1 moves in total) that does **not**
  start with B4: S = (B0, B3, B1, p0, p2, p3), with footprints
  B0 → {p0}, B3 → {p2}, B1 → {B1}, p0 → {B2}, p2 → {B5}, p3 → {p3}.
  These are pairwise disjoint (step 3). x = p3 lies only in the footprint of the last move, which is exactly {p3}.
- Step 6: delete that move, giving S' = (B0, B3, B1, p0, p2). Then T = (B4, B0, B3, B1, p0, p2), with footprints
  B4 → {p3}, B0 → {p0}, B3 → {p2}, B1 → {B1}, p0 → {B2}, p2 → {B5}. These are the same as before, with x = p3 now
  dominated by B4 (step 7).
- Both full plays, p1 B0 B3 B1 p0 p2 p3 and p1 B4 B0 B3 B1 p0 p2, have 7 = b + 1 moves and are legal (also replayed
  mechanically by `checks/replay_play.py`). So starting with the singleton move lost nothing, as the lemma says.

A check by hand for the second play: after p1, B4 dominates p3 (new). B0 dominates p0 (B0 itself was already
dominated by p1). B3 dominates p2. B1 dominates itself (p0 and p2 are dominated; B1 is not, because neither p0 nor
p2 was played). p0 dominates B2 (edge {0,3}; p3 was dominated by B4, but B2 was not dominated, since neither p0
nor p3 was played). p2 dominates B5 (edge {2,3}, same reason). Every move dominated something new.
