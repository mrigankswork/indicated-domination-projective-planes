# The indicated domination game on projective planes

**Result.** Let Π be a projective plane of order q and H its point-line incidence graph. The indicated domination number of H is

- γ_i(H) = q² + q + 1 for every plane of order **q ≥ 3** (Desarguesian or not),
- γ_i(H) = q² + q + 2 = 8 for q = 2 (the Heawood graph; known).

This answers **Question 5.3** of X. Yu, F. Romaniello, J. Liu, R.-X. Hao, *The Heawood graph and the indicated domination game*, [arXiv 2611.38026](https://arxiv.org/abs/2611.38026) (24 November 2026):
the Fano plane is the only plane with γ_i = q² + q + 2. They proved q² + q + 1 ≤ γ_i ≤ q² + q + 2 for every plane and settled q = 2.

The game: Dominator names a vertex that is not yet dominated, Staller selects a vertex of its closed neighbourhood, until every vertex is dominated. Dominator wants few moves, Staller many.

**Proof: [PROOF.md](PROOF.md)** (about two pages).
For q ≥ 4 it is a counting argument by hand, for all planes: Dominator may play anything until q points or q lines have been selected, and then wins with one of two simple strategies (only points, or only lines).
For q = 3 it is a finite computation, with a strategy certificate.
A short hand proof of the q = 3 case, contributed by Federico Romaniello, is in [notes/q3-local-proof.pdf](notes/q3-local-proof.pdf) (checked step by step by a separate Claude session; not peer reviewed). The certificate remains as an independent computer check.

## Beyond projective planes: 2-designs (new, 8 December 2026)
**[DESIGNS.md](DESIGNS.md)** extends the question to incidence graphs of 2-(v,k,λ) designs with b blocks. Proved there: b <= γ_i <= b+1 for every design; γ_i = b under a **packing criterion** (any design with a parallel class, k = 2, k = v-1, affine spaces, point-line designs of PG(n,q) for n >= 3, Hermitian unitals, every STS(13) and STS(15)); γ_i = b for **every** design of fixed block size k on enough points; and bounds on every play (Grundy domination) for a prime criterion and for dense symmetric designs. The Fano plane is the only known design with γ_i != b, and we conjecture it is the only one. The symmetric case with λ >= 2 was claimed independently on 4 December 2026 (FlareZ123/sniper); see the credit section of DESIGNS.md. Not peer reviewed, not in Lean; programs in [checks/designs/](checks/designs/) (`./run_all.sh`).

**The longest play (new, 9 December 2026):** found in a co-drive of GPT-6.2 Sol (OpenAI, via Codex) and Claude Opus 5.5 (Anthropic), not reviewed by a human. [DESIGNS.md, Section 10](DESIGNS.md#10-the-longest-play-for-λ--2-added-9-december-2026): every play has at most b moves when λ >= max{2, k-1} (Theorem 9); for symmetric designs with λ >= 3 and k <= λ(⌊λ/2⌋+1), with λ = 3 and k <= 15, and with λ = 4 and k <= 20 (Theorems 10-12), so for every symmetric design with λ >= 2 and v <= 100 (Corollary 10.5); and Conjecture G (γ_gr = b for every design with λ >= 2), checked with two separately written searches on 100 designs including all 78 triplanes 2-(25,9,3). Programs in [checks/grundy-lambda2/](checks/grundy-lambda2/).

## Status
Not peer reviewed. **No human expert has read it.** Found, written and checked with AI assistance (Claude, Anthropic & GPT-6.2 (OpenAI, via Codex)).

**Lean: the case q ≥ 4 is proved in Lean 4 with Mathlib** ([lean/](lean/), added on 2 December 2026), for every finite projective plane of order q ≥ 4, axioms `propext`, `Classical.choice`, `Quot.sound` only. The cases q = 3 and q = 2 are not in Lean.
Two reviews of the Lean files: a separate Claude instance compared the statement with the paper's definitions and rebuilt and re-checked everything (ACCEPT); Google Gemini read the statement and the proofs as mathematics, without running Lean (ACCEPT).

Reviews of the written proof, both on 1 December 2026:

| review | sections 1-4 (q ≥ 4) | section 5 (q = 3) |
|---|---|---|
| a separate Claude instance, hostile referee, own programs | ACCEPT | recomputed, agrees |
| Google Gemini | ACCEPT | UNSURE twice. First round: no programs had been supplied, so the certificate and its checker were added. Second round (2 December): a clean run of `check_q3.py` proves γ_i ≤ 13 and the lower bound holds, but the certificate file and `check.py` were not in the prompt, and the uniqueness of the plane of order 3 was only cited. Its two questions about `check.py` have answers in the code (`tau` is the exact polynomial, not clamped at 0; `Rs` is R*, the dominated lines minus T); uniqueness is now checked by `checks/unique3.py`. |

Corrections and references are very welcome: please open an issue.

## What can be checked by machine
Lean (q ≥ 4): `cd lean && lake exe cache get && ./check.sh` builds the proof, checks the axioms and replays every file in the kernel checker `leanchecker`. To know what is claimed, read `lean/PlaneStatement.lean` (with Mathlib's `Configuration.ProjectivePlane`) or the theorem `textbook` in `lean/PlaneTextbook.lean` (a bare incidence relation with the textbook axioms).

Programs:

| file | what it checks | time |
|---|---|---|
| `checks/check_q3.py`, `checks/q3_certificate.json` | explicit winning strategy for Dominator on the plane of order 3 (989 positions) | < 1 s |
| `checks/unique3.py` | every projective plane of order 3 is isomorphic to the one used above (exhaustive search over a normal form, explicit isomorphisms) | < 1 s |
| `checks/dp.c` | exact value for q = 2 and q = 3 over all sets of dominated vertices (2^14 and 2^26) | seconds, 64 MB |
| `checks/q3.py`, `checks/q3_exits.py` | independent search for q = 3; the strategy of section 4 carried through for q = 3 (10,764 positions) | seconds |
| `checks/exh.cpp` | q = 4 and q = 5: the written strategy against **every** Staller reply (218,050 and 9,389,762 positions) | seconds, up to 512 MB |
| `checks/check.py` | identity, lemmas and all case conditions asserted at every position of thousands of games on PG(2,q), q = 4, 5, 7, 8, 9, and on the Hall plane of order 9 | seconds |

The proof for q ≥ 4 does not depend on any program. GitHub Actions runs all of them, and the Lean build.

## Prior work we know of
- Proposition 4.1 and Theorem 2.2 of arXiv 2611.38026 (bounds for every plane; q = 2).
- The value for **q = 3** was announced earlier, on 1 December 2026, 16:17 UTC, in [lluiseriksson/frontier-knowledge-hub](https://github.com/lluiseriksson/frontier-knowledge-hub) (commit 9d0d33e). We have not examined that certificate.
- A different proof for all planes was posted later, on 4 December 2026, in FlareZ123/sniper (commit 585539d).
- We found no claim for q ≥ 4 or for all planes. Searched on 1 December 2026 (last at 18:59 UTC), before our first commit (19:01 UTC): arXiv, GitHub code/commits/issues, MathOverflow, Mathematics Stack Exchange, Zenodo, web. Not checked: papers citing 2611.38026 (not indexed yet), OSF, SSRN, subscription databases.

## Acknowledgements
Federico Romaniello (University of Basilicata) pointed out two errors in ancillary files, corrected in a090338, and contributed the q = 3 note in [notes/](notes/).

## Licence
Code: MIT ([LICENSE](LICENSE)). Text: [LICENSE-docs.md](LICENSE-docs.md).
