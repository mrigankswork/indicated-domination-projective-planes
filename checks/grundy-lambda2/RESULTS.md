> **Copied from the working folder on 9 December 2026.** File paths below refer to that working layout. Here:
> `checks/X` and `claude/X` are `X` in this folder; Sol's `sol/search_b_plus_one.py`, `sol/run_triplanes.py`, `sol/theorem-lambda-ge-k-1.md`
> and `sol/*-results.jsonl` are `search_b_plus_one.py`, `run_triplanes.py`, `theorem-lambda-ge-k-1.md` and `results/*.jsonl`;
> `data/claude_rank/all100.log` is `results/claude-all100.log`. The working drafts (`sol/proof-v*.md`, `sol/gap*.md`,
> `sol/lemma-symmetric.md`, `claude/redteam-*.md`, `claude/NOVELTY.md`, `claude/SEARCH-NOTES.md`, the lemma probe) are not included.
> The 78 triplane inputs are not included; `fetch_triplanes.py` downloads and hash-checks them.

# RESULTS: grundy-lambda2 (longest legal play on incidence graphs of 2-designs)

Maintained by Claude. Last update: 2026-12-09. **Nothing here is peer reviewed or checked by a human expert.**
Conjecture G: for a 2-(v,k,λ) design with 2 <= k < v, γ_gr(H(D)) = b if λ >= 2 and b+1 if λ = 1.

## 1. Status summary

| item | status | evidence |
|---|---|---|
| λ = 1 half (γ_gr = b+1) | **proved, not new** | claude/LAMBDA1.md: an explicit play of length b+1 plus the rank bound; also a corollary of Bacsó–Brešar–Kuenzel–Rall Thm 17. Prior: Yu et al. 2611.38026 Prop 4.1 (projective planes), FlareZ123/sniper commit 1480661 (affine planes). Cite these, don't claim it. |
| λ >= 2 with λ >= k-1 (every play <= b) | **proof draft by Sol; Claude: no defect found** | sol/theorem-lambda-ge-k-1.md; red-team in claude/redteam-theorem-lambda-ge-k-1.md. Still needs a Phase 0 check of this exact statement, an outside referee, and Gemini. |
| λ >= 2 symmetric, parameters 2-(16,6,2), 2-(15,7,3), 2-(25,9,3) | **proof draft by Sol; Claude: no defect found** | sol/lemma-symmetric.md + proof-v2 reduction; red-team claude/redteam-lemma-symmetric.md. Computer-free; 2-(15,7,3) was already covered by DESIGNS Thm 6. |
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
Evidence labels: 11 × two fully independent searches; 89 × two searches sharing one proved pruning rule (SINGLETON-LEMMA.md)

| design | parameters | r | b | Sol (b+1?) | Claude, rank+min+sing | Claude, no singleton rule | longest play | evidence |
|---|---|---|---|---|---|---|---|---|
| sol-biplane16-01 | 2-(16,6,2) | 6 | 16 | NO | NO | NO (0.5 s) | 16 | two fully independent searches |
| sol-biplane16-02 | 2-(16,6,2) | 6 | 16 | NO | NO | NO (0.5 s) | 16 | two fully independent searches |
| sol-biplane16-03 | 2-(16,6,2) | 6 | 16 | NO | NO | NO (0.5 s) | 16 | two fully independent searches |
| sol-library25-07 | 2-(25,9,3) | 9 | 25 | NO | NO | not run | 25 | two searches sharing one proved pruning rule (SINGLETON-LEMMA.md) |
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
| sol-library25-07 | 1 | trivial group | pending |
| sol-spence25-03 | 24 | largest group | pending |
| sol-spence25-06 | 12 | one more | pending |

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
