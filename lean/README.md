# Lean proof: planes of order q >= 4

Theorem (`IndicatedDomination.indicatedDominationNumber_incidenceGraph`, `PlaneStatement.lean`): for every finite projective plane (Mathlib's `Configuration.ProjectivePlane`, so Desarguesian or not) of order q >= 4, the indicated domination number of its incidence graph is q^2 + q + 1. `isLeast_dominatorWins` states the same without `sInf`.
Not covered in Lean: q = 3 (finite computation, see `../PROOF.md` section 5) and q = 2.

| File | Content |
|---|---|
| `PlaneStatement.lean` | the game on any graph, the number, the incidence graph, the bridge to Mathlib, the two main theorems. **To know what is claimed, read this file only.** |
| `PlaneCore.lean` | counting: lines meeting a point set (Bonferroni, gain of 1 for a collinear triple), at most two extending points of a q-arc (Lemma 2) |
| `PlaneGame.lean` | the game on (S, T), the strategy of Lemma 1\*, section 4, the induction, the lower bound |
| `PlaneTextbook.lean` | the theorem again without Mathlib's plane class: a bare incidence relation with the textbook axioms (written by the referee instance as a test) |
| `PlanePG.lean` | corollary for PG(2,K) with at least 4 elements in K (so the theorem is about something), two small sanity checks |
| `PlaneAxioms.lean` | prints the statements and the axioms |

Versions: Lean 4.33.1 and Mathlib v4.33.1. Build: `lake exe cache get && ./check.sh`. It compiles every file, checks the axioms (`propext`, `Classical.choice`, `Quot.sound`) and replays each file in `leanchecker`.

How it differs from the written proof (same strategy, shorter bookkeeping):
- The potential e is replaced by plain counts. With n moves left (n + s + t = v), e < 0 is the same as |U| + |W| <= n, and (1.2) becomes: the game ends within |U| + |W| moves whatever is played (`win_of_card`).
- The condition |R*| >= s becomes |W| <= n. The invariant e + b < tau_s becomes |U| + |W| + b <= n + m(m+1)/2 with m = q - s (`lineStrategy`).
- K is not needed. Only two inequalities are used: s points meet at least s(q+1) - s(s-1)/2 lines (`bonf`), and one more if three of them are collinear (`bonf'`).
- In section 4(b) the third case (Staller selects u and s + 1 = q) is not separate: `caseA` allows s = q.

Reading notes for a Lean beginner
- `DominatorWins G n X` is a recursive definition. X is the set of selected vertices; "Dominator can force the end within n more moves". `∃ z` is Dominator's choice, `∀ y` is Staller's.
- `sInf {n | ...}` is the least such n. `sInf` of an empty set would be 0, therefore `IsLeast` is proved separately: the number is attained and nothing smaller works.
- `module` / `public import` only change what is loaded from imported files. They are used to stay under the memory limit; they do not change what is proved. That `#print axioms` sees a `sorry` through a module was tested, and `leanchecker` was tested on a false theorem (it rejected it).
