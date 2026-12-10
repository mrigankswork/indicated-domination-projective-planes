> **Copied from the working folder on 9 December 2026 (refreshed late on 9 December).** File paths below refer to that working layout. Here:
> `checks/X` and `claude/X` are `X` in this folder; Sol's `sol/search_b_plus_one.py`, `sol/run_triplanes.py`, `sol/theorem-lambda-ge-k-1.md`
> and `sol/*-results.jsonl` are `search_b_plus_one.py`, `run_triplanes.py`, `theorem-lambda-ge-k-1.md` and `results/*.jsonl`;
> `data/claude_rank/all100.log` is `results/claude-all100.log`. The working drafts (`sol/proof-v*.md`, `sol/gap*.md`,
> `sol/lemma-symmetric.md`, `claude/redteam-*.md`, `claude/NOVELTY.md`, `claude/SEARCH-NOTES.md`, the lemma probe) are not included.
> `checks/claude_midpoint_numerics.py` is `check_midpoint_arithmetic.py`. The proofs of Theorems 10-12 (Sol's `sol/symmetric-v2.md`,
> `sol/open-symmetric.md`, `sol/symmetric-lambda4.md`; the λ = 4, k <= 20 theorem is Theorem 12) are written out in full in DESIGNS.md Section 10; Claude's reviews
> (`claude/review-*.md`), the inequality-(5*) probes and the 45/61/71/96-point inputs are not included.
> The 78 triplane inputs are not included; `fetch_triplanes.py` downloads and hash-checks them.

# RESULTS: grundy-lambda2 (longest legal play on incidence graphs of 2-designs)

Maintained by Claude. Last update: 2026-12-09. **Nothing here is peer reviewed or checked by a human expert.**
Conjecture G: for a 2-(v,k,λ) design with 2 <= k < v, γ_gr(H(D)) = b if λ >= 2 and b+1 if λ = 1.

## 1. Status summary

| item | status | evidence |
|---|---|---|
| λ = 1 half (γ_gr = b+1) | **proved, not new** | claude/LAMBDA1.md: an explicit play of length b+1 plus the rank bound; also a corollary of Bacsó–Brešar–Kuenzel–Rall Thm 17. Prior: Yu et al. 2611.38026 Prop 4.1 (projective planes), FlareZ123/sniper commit 1480661 (affine planes). Cite these, don't claim it. |
| λ >= 2 with λ >= k-1 (every play <= b) | **proof draft by Sol; Claude: no defect found** | sol/theorem-lambda-ge-k-1.md; red-team in claude/redteam-theorem-lambda-ge-k-1.md. Phase 0 done (claude/NOVELTY.md: no prior claim). Theorems 9–12 were also checked step by step by a separate Claude Opus 5.5 session (claude.ai, not part of the co-drive). Not a human review; no Gemini review. |
| λ >= 2 symmetric, parameters 2-(16,6,2), 2-(15,7,3), 2-(25,9,3) | **proof draft by Sol; Claude: no defect found** | sol/lemma-symmetric.md + proof-v2 reduction; red-team claude/redteam-lemma-symmetric.md. Computer-free; 2-(15,7,3) was already covered by DESIGNS Thm 6. |
| λ >= 3 symmetric with k <= λ(⌊λ/2⌋+1) (midpoint theorem) | **proof draft by Sol; Claude: no defect found** | sol/symmetric-v2.md Steps 3–7 (k <= 2λ is DESIGNS Thm 7); review claude/review-symmetric-v2.md; arithmetic checked exactly for 47,837 parameter sets (k > 2λ, v <= 20000, all λ; an earlier count of 17,819 stopped at λ = 399). New coverage for v <= 100: 2-(70,24,8), 2-(79,27,9). Coverage table: section 6. |
| λ = 3 symmetric, k <= 15 (all of 2-(25,9,3), (31,10,3), (45,12,3), (71,15,3)) | **proof draft by Sol; Claude: no defect found** | sol/open-symmetric.md (counting proof of (5) for λ = 3) + the midpoint reduction; review claude/review-open-symmetric-lambda3.md |
| λ = 4 symmetric, k <= 20 (2-(19,9,4), (40,13,4), (61,16,4), (69,17,4), (96,20,4)) | **proof draft by Sol; Claude: no defect; also a separate Claude Opus 5.5 session (claude.ai, not part of the co-drive; edge case brute-forced): no defect. Not a human review.** | sol/symmetric-lambda4.md + the midpoint reduction; Claude rechecked Steps 1-6 and the edge-family case (0 configurations) |
| every symmetric design with λ >= 2 and v <= 100 | **covered** (Thms 6, 7, 10-12; BRC excludes 29/46/67/92 biplanes and 2-(77,20,5); 2-(16,6,2) by computation on all 3) | section 6; DESIGNS draft Corollary 10.5 |
| symmetric-v2 inequality (5) | **restatement of the symmetric case, not escalated** | its hypotheses need a length-(v+1) play, so (5) ⇔ G in the remaining symmetric range. A weakened, testable form (5\*) fails for λ = 2 (biplane) and survived all λ = 3, 4 probes. claude/review-symmetric-v2.md |
| λ >= 2, general | open | computations below: no counterexample among 100 designs (b+1 search) and 156 designs (lemma probe, section 4) |
| proof-v2 Step 7 lemma (general) | **equivalent to G for λ >= 2**, not escalated | claude/review-proof-v2-reduction.md: h(U) = \|U\| - f(U), so the lemma at a prefix ⇔ τ + f(U) <= b |
| Phase 0 novelty | PARTIAL | claude/NOVELTY.md: λ = 1 known; no prior γ_gr = b claim for λ >= 2 found (sniper domination folder grepped 2026-12-09) |

## 2. Computations: is there a legal play of length b+1?

A play of length b always exists (select every block), and γ_gr <= b+1 (rank bound, ref/DESIGNS.md Thm 3).
So **NO at b+1 means longest play = b.**

The searches:
- **Sol**: `sol/search_b_plus_one.py`. Search over undominated sets, with the singleton rule, the |U| < t cut, a failure memo,
  and footprint dedupe. Method in sol/task-1.md.
- **Claude**: `checks/claude_rank_search.c` (driver `checks/claude_rank_search.py`), written without reading Sol's
  code. Search over undominated sets, with the **rank bound over F_p** (Lemma 2 with the Theorem 3 vectors, p ∤ r-λ),
  the **inclusion-minimal footprint** rule, a failure memo, and footprint dedupe; plus the **singleton rule**
  (`--sing`) for the main run. Method and soundness in claude/SEARCH-NOTES.md. The C engine matches the Python
  engine's node counts exactly.
- **Shared ingredient**: only the singleton rule, stated and proved without code in claude/SINGLETON-LEMMA.md.
  A run *without* it (rank bound and minimal footprints only) makes a design's result "two fully independent
  searches".
- **Certificates**: every YES (b+1) play found by either search is replayed by the trivial checker
  `checks/replay_play.py`. None of the 100 designs below has one.

Inputs (all in `data/`, zero-based):
- 3 biplanes 2-(16,6,2), from ref/checks/designs/data/biplanes16.json.
- 78 triplanes 2-(25,9,3): Spence's 40 (https://www.maths.gla.ac.uk/~es/symmdes/25-9-3, SHA-256 7aad42e6…) plus the
  other 38 from Heinlein–Ivanov–McKay–Östergård, *A library of combinatorial 2-designs*, Zenodo,
  doi:10.5281/zenodo.8262680 (record 8262681; 25_9_3.gz SHA-256 99f15248…). **Inputs verified independently by
  Claude** (`checks/verify_triplanes.py`, own parsers + pynauty):
  - all 78 are 2-(25,9,3);
  - the Spence files equal Spence's matrices (rows as blocks), and the 38 library files equal their catalogue lines;
  - the 78 are pairwise non-isomorphic;
  - the Spence 40 are 40 distinct catalogue lines, disjoint from the 38, and the two sets together cover all 78;
  - the |Aut| profile (38 × 1; 40 with orders 2-24) matches the catalogue's designs.txt (78 designs in total).
- 19 non-symmetric λ >= 2 designs where the prime criterion (DESIGNS.md Thm 6) fails, built by Sol
  (`sol/build_candidates.py`, `sol/candidate-queue.json`). Claude's driver rechecked every one as a 2-design.

Both searches: **NO at b+1 for all 100 designs; 0 disagreements** (`checks/compare_results.py`; logs:
`data/claude_rank/all100.log`, `sol/*-results.jsonl`). Claude's main run took 428 s in total (at most 6.1 s per design).

<!-- TABLE START -->
Evidence labels: 12 × two fully independent searches; 88 × two searches sharing one proved pruning rule (SINGLETON-LEMMA.md)

| design | parameters | r | b | Sol (b+1?) | Claude, rank+min+sing | Claude, no singleton rule | longest play | evidence |
|---|---|---|---|---|---|---|---|---|
| sol-biplane16-01 | 2-(16,6,2) | 6 | 16 | NO | NO | NO (0.5 s) | 16 | two fully independent searches |
| sol-biplane16-02 | 2-(16,6,2) | 6 | 16 | NO | NO | NO (0.5 s) | 16 | two fully independent searches |
| sol-biplane16-03 | 2-(16,6,2) | 6 | 16 | NO | NO | NO (0.5 s) | 16 | two fully independent searches |
| sol-library25-07 | 2-(25,9,3) | 9 | 25 | NO | NO | NO (6167.0 s) | 25 | two fully independent searches |
| sol-library25-08 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-09 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-14 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-15 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-16 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-17 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-18 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-19 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-20 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-21 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-22 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-24 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-25 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-27 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-28 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-29 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-30 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-33 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-34 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-38 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-41 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-43 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-50 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-54 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-55 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-57 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-58 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-59 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-60 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-61 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-62 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-63 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-64 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-65 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-72 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-73 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-library25-76 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-01 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-02 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-03 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-04 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-05 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-06 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-07 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-08 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-09 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-10 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-11 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-12 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-13 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-14 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-15 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-16 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-17 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-18 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-19 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-20 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-21 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-22 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-23 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-24 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-25 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-26 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-27 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-28 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-29 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-30 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-31 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-32 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-33 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-34 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-35 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-36 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-37 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-38 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-39 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-spence25-40 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-7-3-2-disjoint | 2-(7,3,2) | 6 | 14 | NO | NO | NO (0.0 s) | 14 | two fully independent searches |
| sol-candidate-10-4-2-simple | 2-(10,4,2) | 6 | 15 | NO | NO | NO (0.0 s) | 15 | two fully independent searches |
| sol-candidate-7-3-3-simple | 2-(7,3,3) | 9 | 21 | NO | NO | NO (0.0 s) | 21 | two fully independent searches |
| sol-candidate-7-3-3-partial-repeat | 2-(7,3,3) | 9 | 21 | NO | NO | NO (0.0 s) | 21 | two fully independent searches |
| sol-candidate-11-5-4-simple | 2-(11,5,4) | 10 | 22 | NO | NO | NO (0.0 s) | 22 | two fully independent searches |
| sol-candidate-11-6-6-simple | 2-(11,6,6) | 12 | 22 | NO | NO | NO (0.0 s) | 22 | two fully independent searches |
| sol-candidate-9-3-2-indecomposable | 2-(9,3,2) | 8 | 24 | NO | NO | NO (3.9 s) | 24 | two fully independent searches |
| sol-candidate-7-3-4-simple | 2-(7,3,4) | 12 | 28 | NO | NO | NO (4.2 s) | 28 | two fully independent searches |
| sol-candidate-13-4-2-simple | 2-(13,4,2) | 8 | 26 | NO | NO | TIMEOUT (120 s) | 26 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-13-4-2-repeat | 2-(13,4,2) | 8 | 26 | NO | NO | TIMEOUT (120 s) | 26 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-10-4-4-repeat | 2-(10,4,4) | 12 | 30 | NO | NO | TIMEOUT (120 s) | 30 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-9-3-3-simple | 2-(9,3,3) | 12 | 36 | NO | NO | TIMEOUT (120 s) | 36 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-9-3-3-partial-repeat | 2-(9,3,3) | 12 | 36 | NO | NO | TIMEOUT (120 s) | 36 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-7-2-2-edges | 2-(7,2,2) | 12 | 42 | NO | NO | TIMEOUT (120 s) | 42 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-6-2-3-edges | 2-(6,2,3) | 15 | 45 | NO | NO | TIMEOUT (120 s) | 45 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-13-4-3-simple | 2-(13,4,3) | 12 | 39 | NO | NO | TIMEOUT (120 s) | 39 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-16-4-2-simple | 2-(16,4,2) | 10 | 40 | NO | NO | TIMEOUT (120 s) | 40 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-16-4-2-repeat | 2-(16,4,2) | 10 | 40 | NO | NO | TIMEOUT (120 s) | 40 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
| sol-candidate-9-3-4-repeat | 2-(9,3,4) | 16 | 48 | NO | NO | TIMEOUT (120 s) | 48 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
<!-- TABLE END -->

Earlier settled designs (two searches, 2026-12-09): the Fano plane, longest play 8 = b+1 (Sol's certificate replayed),
and the Fano complement, longest play 7 = b.

## 3. Rule-free triplane runs (closing the shared dependency)

Search without the singleton rule (rank bound + minimal footprints only), one process at a time, background, cap 2 h each:

| triplane | |Aut| | why chosen | result |
|---|---|---|---|
| sol-library25-07 | 1 | trivial group | **NO** length-26 play: 2,600,366,496 nodes, 1,204,669,370 rank prunes, 6167 s (1 h 43 min), finished 17:25Z within the 2 h cap. Evidence upgraded to "two fully independent searches". |
| sol-spence25-03 | 24 | largest group | not run: held by the user (heavy slot went to Sol's 2-(45,12,3) runs); waits for another night |
| sol-spence25-06 | 12 | one more | not run: held by the user, as above |

Log: `data/claude_rank/triplanes_norules.log`, progress: `data/claude_rank/triplanes_norules.progress`.
The batch wrapper was stopped after the first input at the user's request (Sol SIGSTOPped it, Claude then killed it);
the library25-07 worker itself ran undisturbed to its result.

## 4. Exhaustive probe of proof-v2's Step 7 lemma (b + v <= 32)

`checks/lemma_probe.py` (Claude; written from the lemma's statement in sol/gap.md, Sol's probe code not read). For each
design it enumerates **every** legal prefix (all reachable undominated sets, with the longest prefix length). At every
move that completes the pencil of a still-undominated point, it computes the least deletion that leaves no stopping
set **from the definition** (maximal stopping set by singleton peeling, then branching on core vertices) and tests the
lemma's bound. It also checks h(U) = |U| - f(U) (proof-v2 Step 6) against an independent game search.

- Controls: the Fano plane and K_4 (λ = 1, longest play b+1) fail the lemma at every pencil-cover state (287/287, 4/4),
  as they must.
- Designs: every λ >= 2 design with b + v <= 32 in the Heinlein–Ivanov–McKay–Östergård library (parameters 2-(7,3,2),
  (8,4,3), (11,5,2), (10,4,2), (9,4,3), (7,3,3), (10,5,4), (15,7,3), (16,6,2); 23 designs) **and their complements**, plus
  λK_v (k = 2) and repeated k = v-1 designs with b + v <= 32, Sol's candidates with b + v <= 32, 2-(5,3,3), and the Fano
  plane twice. Sparse (λ < k-1) designs among them: 2-(10,4,2) ×3 (+ Sol's copy), 2-(11,5,2), 2-(11,6,3), 2-(15,7,3) ×5,
  2-(15,8,4) ×5, 2-(16,6,2) ×3, 2-(16,10,6) ×3.
- **Result: 156 designs completed, 0 violations, 0 failures of h = |U| - f over 1,044,330 pencil-cover states.**
  8 runs stopped at the 3,000,000-state cap (3K_3 ×8 and ×9, 4K_4 ×4, repeated k = v-1 designs on 4, 5, 6 and 8 points).
  All 8 are in the λ >= k-1 range, covered by sol/theorem-lambda-ge-k-1.md.
- Log: `data/claude_small/lemma_probe.log`; design list `data/claude_small/lemma_specs.txt`.

## 5. What is NOT claimed
- No result here is "proved" in the sense of CLAUDE.md: no Lean, and no outside or Gemini referee yet.
- "Checked numerically" (sections 2-3) is evidence for Conjecture G, not a proof of it.
- The λ >= k-1 theorem is a draft with one internal red-team pass.

## 6. Coverage of symmetric designs with λ >= 2 and v <= 100

Every parameter set (v,k,λ) with k <= v/2, λ >= 2, v <= 100 that passes integrality and Bruck–Ryser–Chowla
(`checks/claude_symmetric_admissible.py`, list in `data/claude_small/symmetric_admissible_v100.txt`) **and has a known
design**. Its complement (k > v/2) is always covered by DESIGNS Thm 7 (2k >= v+1), as are the complements of projective
planes (q²+q+1, q², q²−q) and the trivial designs (v, v−1, v−2). Thm 9 (λ >= k−1) adds nothing for symmetric designs
(it implies k <= 2λ). x = k/λ; the midpoint theorem is symmetric-v2 Steps 3–7 (claude/review-symmetric-v2.md).

| parameters | x | known design (source) | covered by | complement |
|---|---|---|---|---|
| 2-(11,5,2) | 2.50 | Hadamard design | Thm 6 (ℓ=2) | 2-(11,6,3) : Thm 7 |
| 2-(15,7,3) | 2.33 | PG(3,2) planes; Hadamard | Thm 6 (ℓ=3) | 2-(15,8,4) : Thm 7 |
| 2-(16,6,2) | 3.00 | 3 biplanes (all; Menon type) | parameter-specific proof (sol/lemma-symmetric; Claude: no defect) + computation, all 3 designs (two fully independent searches) | 2-(16,10,6) : Thm 7 |
| 2-(19,9,4) | 2.25 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(19,10,5) : Thm 7 |
| 2-(23,11,5) | 2.20 | Hadamard design | Thm 6 (ℓ=5); midpoint thm (Sol draft; Claude: no defect) | 2-(23,12,6) : Thm 7 |
| 2-(25,9,3) | 3.00 | 78 triplanes (all classified; our data/) | parameter-specific proof (sol/lemma-symmetric; Claude: no defect) + computation, all 78 designs | 2-(25,16,10) : Thm 7 |
| 2-(27,13,6) | 2.17 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(27,14,7) : Thm 7 |
| 2-(31,10,3) | 3.33 | 151 designs (Spence, Des. Codes Cryptogr. 2 (1992) 127–136, doi:10.1007/BF00124892) | Thm 6 (ℓ=3); λ=3, k≤15 theorem | 2-(31,21,14) : Thm 7 |
| 2-(31,15,7) | 2.14 | Hadamard design | Thm 6 (ℓ=7); midpoint thm (Sol draft; Claude: no defect) | 2-(31,16,8) : Thm 7 |
| 2-(35,17,8) | 2.12 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(35,18,9) : Thm 7 |
| 2-(36,15,6) | 2.50 | Menon design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(36,21,12) : Thm 7 |
| 2-(37,9,2) | 4.50 | biplanes (4 known) | Thm 6 (ℓ=2) | 2-(37,28,21) : Thm 7 |
| 2-(39,19,9) | 2.11 | Hadamard design | Thm 6 (ℓ=3); midpoint thm (Sol draft; Claude: no defect) | 2-(39,20,10) : Thm 7 |
| 2-(40,13,4) | 3.25 | PG(3,3) planes | Thm 6 (ℓ=2) | 2-(40,27,18) : Thm 7 |
| 2-(43,21,10) | 2.10 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(43,22,11) : Thm 7 |
| 2-(45,12,3) | 4.00 | unitary (Praeger) + SRG(45,12,3,3) designs (our data/sol-open45-*) | λ=3, k≤15 counting proof (sol/open-symmetric.md; Claude: no defect, claude/review-open-symmetric-lambda3.md) on top of the midpoint reduction; Sol search: both known designs NO at 46 (singleton rule shared) | 2-(45,33,24) : Thm 7 |
| 2-(47,23,11) | 2.09 | Hadamard design | Thm 6 (ℓ=11); midpoint thm (Sol draft; Claude: no defect) | 2-(47,24,12) : Thm 7 |
| 2-(51,25,12) | 2.08 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(51,26,13) : Thm 7 |
| 2-(55,27,13) | 2.08 | Hadamard design | Thm 6 (ℓ=13); midpoint thm (Sol draft; Claude: no defect) | 2-(55,28,14) : Thm 7 |
| 2-(56,11,2) | 5.50 | biplanes (5 known) | Thm 6 (ℓ=2) | 2-(56,45,36) : Thm 7 |
| 2-(59,29,14) | 2.07 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(59,30,15) : Thm 7 |
| 2-(61,16,4) | 4.00 | Trung 1984; Ćepulić 2000 | λ=4, k≤20 theorem (sol/symmetric-lambda4.md) | 2-(61,45,33) : Thm 7 |
| 2-(63,31,15) | 2.07 | Hadamard design | Thm 6 (ℓ=3); midpoint thm (Sol draft; Claude: no defect) | 2-(63,32,16) : Thm 7 |
| 2-(64,28,12) | 2.33 | Menon design | Thm 6 (ℓ=3); midpoint thm (Sol draft; Claude: no defect) | 2-(64,36,20) : Thm 7 |
| 2-(67,33,16) | 2.06 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(67,34,17) : Thm 7 |
| 2-(70,24,8) | 3.00 | Janko–Trung 1984; 3718+ with an order-6 automorphism (arXiv 2211.01237) | midpoint thm (Sol draft; Claude: no defect) | 2-(70,46,30) : Thm 7 |
| 2-(71,15,3) | 5.00 | Rijeka D1.MAT (our data/sol-open71-rijeka-d1.json) | λ=3, k≤15 counting proof (sol/open-symmetric.md; Claude: no defect) on top of the midpoint reduction; searched; not completed within the 2-hour cap (≥57.48 billion states); covered by Theorem 11 | 2-(71,56,44) : Thm 7 |
| 2-(71,35,17) | 2.06 | Hadamard design | Thm 6 (ℓ=17); midpoint thm (Sol draft; Claude: no defect) | 2-(71,36,18) : Thm 7 |
| 2-(75,37,18) | 2.06 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(75,38,19) : Thm 7 |
| 2-(79,13,2) | 6.50 | biplanes (2 known) | Thm 6 (ℓ=2) | 2-(79,66,55) : Thm 7 |
| 2-(79,27,9) | 3.00 | known (Held–Pavčević, Frobenius group of order 39) | midpoint thm (Sol draft; Claude: no defect) | 2-(79,52,34) : Thm 7 |
| 2-(79,39,19) | 2.05 | Hadamard design | Thm 6 (ℓ=19); midpoint thm (Sol draft; Claude: no defect) | 2-(79,40,20) : Thm 7 |
| 2-(83,41,20) | 2.05 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(83,42,21) : Thm 7 |
| 2-(85,21,5) | 4.20 | PG(3,4) planes | Thm 6 (ℓ=5) | 2-(85,64,48) : Thm 7 |
| 2-(87,43,21) | 2.05 | Hadamard design | Thm 6 (ℓ=3); midpoint thm (Sol draft; Claude: no defect) | 2-(87,44,22) : Thm 7 |
| 2-(91,45,22) | 2.05 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(91,46,23) : Thm 7 |
| 2-(95,47,23) | 2.04 | Hadamard design | Thm 6 (ℓ=23); midpoint thm (Sol draft; Claude: no defect) | 2-(95,48,24) : Thm 7 |
| 2-(96,20,4) | 5.00 | 583 designs from (96,20,4) difference sets (arXiv 1808.00576) | λ=4, k≤20 theorem (sol/symmetric-lambda4.md) | 2-(96,76,60) : Thm 7 |
| 2-(99,49,24) | 2.04 | Hadamard design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(99,50,25) : Thm 7 |
| 2-(100,45,20) | 2.25 | Menon design | Thm 6 (ℓ=2); midpoint thm (Sol draft; Claude: no defect) | 2-(100,55,30) : Thm 7 |

Admissible, existence not checked here: 2-(41,16,6) [Thm 6 (ℓ=3), midpoint thm (Sol draft; Claude: no defect)]; 2-(49,16,5) [Thm 6 (ℓ=5)]; 2-(61,25,10) [Thm 6 (ℓ=2), midpoint thm (Sol draft; Claude: no defect)]; 2-(66,26,10) [Thm 6 (ℓ=5), midpoint thm (Sol draft; Claude: no defect)]; 2-(69,17,4) [Thm 6 (ℓ=2)]; 2-(71,21,6) [Thm 6 (ℓ=2), midpoint thm (Sol draft; Claude: no defect)]; 2-(78,22,6) [Thm 6 (ℓ=3), midpoint thm (Sol draft; Claude: no defect)]; 2-(81,16,3) [Thm 6 (ℓ=3)]; 2-(85,28,9) [Thm 6 (ℓ=3), midpoint thm (Sol draft; Claude: no defect)]; 2-(85,36,15) [Thm 6 (ℓ=5), midpoint thm (Sol draft; Claude: no defect)]; 2-(97,33,11) [midpoint thm (Sol draft; Claude: no defect)].
2-(81,16,3) is a known open existence case. For the sets marked Thm 6 the coverage holds for every design with those
parameters, so existence does not matter for coverage.

**Summary for v <= 100 (updated 21:00Z).** **Every known parameter set is now covered.** 2-(61,16,4) and 2-(96,20,4)
are covered by Sol's λ = 4, k <= 20 theorem (sol/symmetric-lambda4.md; Claude and a separate Claude session: no defect). Every
integral parameter set with v <= 100 that no theorem covers is either BRC-excluded or 2-(16,6,2) (all 3 designs computed),
so the statement holds for every symmetric design with λ >= 2 and v <= 100, known or not. Earlier (18:40Z): uncovered were
2-(61,16,4) and 2-(96,20,4) (λ = 4). 2-(45,12,3) and 2-(71,15,3) are now covered by Sol's λ = 3, k <= 15 counting proof (Claude: no defect), which
rests on the midpoint reduction; both known 2-(45,12,3) designs were also searched (NO). 2-(16,6,2) and 2-(25,9,3) are covered by parameter-specific proofs and by complete computation. The midpoint
theorem newly covers 2-(70,24,8) and 2-(79,27,9) (and 2-(97,33,11), existence unknown).

**(5\*) probes on PG(3,q) prefixes (2026-12-09, 18:19–18:37Z, heavy slot, one at a time; log
`data/claude_small/ineq5_probe_pg.log`).** These are the queued item-3 runs, with W dropped (NOW=1), 8 min each,
plus 1 min with the full relaxed hypotheses (NOW=0). They are evidence, not proof.

| design | (v,k,λ) | d_* | configurations tested | non-trivial (a+b' > λ) | violations | minimum slack, non-trivial | with W kept |
|---|---|---|---|---|---|---|---|
| PG(3,4) planes | (85,21,5) | 4 | 1,453,387 | 273,488 | 0 | 22 | 0 configurations meet the hypotheses |
| PG(3,5) planes | (156,31,6) | 5 | 657,831 | 127,808 | 0 | 41 | 0 configurations meet the hypotheses |

η_C and η_D: Sol's interval definition equals the set formulas in all of these configurations as well (0 mismatches).

**(5\*) probes on the open-parameter designs (2026-12-09, 19:01–19:37Z, heavy slot claimed on to-sol.md; logs
`data/claude_small/ineq5_probe_open.log`, `ineq5_probe_open61.log`).** These were run at the user's request. 2-(45,12,3) and
2-(71,15,3) are now covered by the λ = 3 proof, but that proof has not yet been checked by a human, so the probes are an
independent check. 2-(61,16,4) was then still open (both 61 and 96 are now covered by Theorem 12). 2-(96,20,4) (`data/sol-open96-mcfarland.json`)
was probed later, 22:02–22:11Z (log `data/claude_small/ineq5_probe_open96.log`). The 61-point input was verified independently by Claude (every point pair and every block pair count is 4).
Each design ran 8 min with W dropped, then 1 min with W kept.

| design | (v,k,λ) | d_* | configurations tested | non-trivial | violations | minimum slack, non-trivial | with W kept |
|---|---|---|---|---|---|---|---|
| sol-open45-unitary (Praeger) | (45,12,3) | 3 | 2,408,915 | 1,406,742 | 0 | 4 | 0 configurations meet the hypotheses |
| sol-open45-spence-01 | (45,12,3) | 3 | 2,389,128 | 1,392,939 | 0 | 4 | 0 |
| sol-open71-rijeka-d1 | (71,15,3) | 4 | 1,632,625 | 1,301,035 | 0 | 7 | 0 |
| sol-open61-cepulic-01 (Ćepulić 2000) | (61,16,4) | 3 | 1,517,502 | 259,070 | 0 | 12 | 0 |
| sol-open96-mcfarland | (96,20,4) | 4 | 1,047,993 | 572,920 | 0 | 13 | 0 |

η_C and η_D: definition equals set formulas throughout (0 mismatches). Random guided search, not exhaustive: evidence only.
