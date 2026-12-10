# checks/grundy-lambda2: the longest play for λ >= 2 (DESIGNS.md, Section 10)

Question: for a 2-(v,k,λ) design with λ >= 2, does the incidence graph have a legal play (closed-neighbourhood
sequence) of length b+1? A play of length b always exists, and b+1 is the maximum (DESIGNS.md, Theorem 3).
Conjecture G says the answer is always no. Not peer reviewed.

## Reproduce

Needs Python 3.10+ and a C compiler. `verify_triplanes.py` also needs `pynauty`.

```sh
./run.sh               # 3 biplanes + 19 non-symmetric designs, both searches, then compare (about 30 s)
./run.sh triplanes     # also downloads the 78 triplanes 2-(25,9,3) (SHA-256 checked) and runs both searches on them
python3 fetch_triplanes.py data            # only the download: data/sol-spence25-NN.json, data/sol-library25-NN.json
python3 verify_triplanes.py data/spence-25-9-3.txt data/25_9_3.gz data   # input checks (pynauty)
python3 compare_results.py results/claude-all100.log results/*.jsonl     # the recorded 100-design comparison
python3 replay_play.py certificate.json    # trivial legality check of any claimed play
python3 check_midpoint_arithmetic.py      # exact arithmetic of Theorem 10, all parameter sets with k > 2λ, v <= 20000, every λ: 47,837 sets (about 2 min)
python3 check_lambda4_edges.py            # the edge-family case of Theorem 12 (expected: 0)
```

Expected: `DISAGREEMENTS: 0`; every design answers NO at b+1, so the longest play is b.

## Files

| file | what it is |
|---|---|
| `search_b_plus_one.py`, `run_triplanes.py` | search 1 (Sol): search over undominated sets; singleton rule, a cardinality cut, a failure memo |
| `claude_rank_search.py`, `claude_rank_search.c` | search 2 (Claude), written without reading search 1: rank bound over F_p (DESIGNS.md Lemma 2), minimal footprints, optional singleton rule (`--sing`); C engine with a Python driver and an equivalent pure-Python engine |
| `replay_play.py` | trivial checker: replays a claimed play move by move |
| `verify_triplanes.py` | checks the 78 triplane inputs: 2-(25,9,3), equal to the sources, pairwise non-isomorphic (nauty), the Spence 40 plus 38 = all 78 library classes |
| `fetch_triplanes.py` | downloads both triplane sources and checks their SHA-256 hashes (the triplanes are not stored here) |
| `compare_results.py` | design-by-design comparison of the two searches |
| `data/` | the 3 biplanes 2-(16,6,2) and 19 non-symmetric designs (`candidate-queue.json` lists their parameters) |
| `results/` | recorded outputs: search 1 (`*-results.jsonl`) and search 2 (`claude-all100.log`) on all 100 designs |
| `RESULTS.md` | full table with evidence labels (copied from the working folder; see its path note) |
| `SINGLETON-LEMMA.md` | the one pruning rule both searches share, as a standalone lemma with proof and a worked example |
| `LAMBDA1.md` | the λ = 1 case (γ_gr = b+1; known) with the exact statement of Bacsó et al., Theorem 17 |
| `theorem-lambda-ge-k-1.md` | Sol's proof of Theorem 9 (λ >= max{2, k-1}), as reviewed |
| `check_midpoint_arithmetic.py` | exact check of the inequalities in Theorem 10, steps 1-4, for every integral symmetric parameter set with k > 2λ and v <= 20000, all λ (λ runs to (20000-3)/4, since k > 2λ forces v >= 4λ+3; λ = 2 with k odd is left out by the prime criterion): 47,837 sets, 0 failures |
| `check_lambda4_edges.py` | brute force of the last case (eight 5-sets on seven points) of Theorem 12 |

Triplane sources: Spence, https://www.maths.gla.ac.uk/~es/symmdes/25-9-3 (SHA-256 7aad42e6…e5e0);
Heinlein, Ivanov, McKay, Östergård, *A library of combinatorial 2-designs*, Zenodo, doi:10.5281/zenodo.8262680,
file 25_9_3.gz (SHA-256 99f15248…79ba). The full hashes are in `fetch_triplanes.py`.
