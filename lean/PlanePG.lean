/-
Corollary for the Desarguesian planes PG(2,K): the hypotheses of the main theorem are satisfied by
real planes. Sanity checks of the game definition on small graphs.
Found and written with AI assistance (Claude, Anthropic).
-/
module

public import PlaneStatement
public import Mathlib.LinearAlgebra.Projectivization.Cardinality
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section

open scoped LinearAlgebra.Projectivization
open Configuration Configuration.ofField

namespace IndicatedDomination

variable (K : Type*) [Field K] [DecidableEq K] [Finite K]

theorem order_PG :
    ProjectivePlane.order (ℙ K (Fin 3 → K)) (ℙ K (Fin 3 → K)) = Nat.card K := by
  have h1 := Projectivization.card_of_finrank K (Fin 3 → K) (n := 3) (by simp)
  have : Finite (ℙ K (Fin 3 → K)) := inferInstance
  cases nonempty_fintype (ℙ K (Fin 3 → K))
  have h2 := ProjectivePlane.card_points (ℙ K (Fin 3 → K)) (ℙ K (Fin 3 → K))
  rw [Nat.card_eq_fintype_card, h2] at h1
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, pow_zero, pow_one] at h1
  generalize ProjectivePlane.order (ℙ K (Fin 3 → K)) (ℙ K (Fin 3 → K)) = a at *
  generalize Nat.card K = b at *
  rcases Nat.lt_trichotomy a b with h | h | h
  · nlinarith
  · exact h
  · nlinarith

/-- The indicated domination number of the incidence graph of PG(2,K), for `|K| ≥ 4`. -/
theorem indicatedDominationNumber_PG (hK : 4 ≤ Nat.card K) :
    indicatedDominationNumber (incidenceGraph (ℙ K (Fin 3 → K)) (ℙ K (Fin 3 → K))) =
      Nat.card K ^ 2 + Nat.card K + 1 := by
  have h := indicatedDominationNumber_incidenceGraph (ℙ K (Fin 3 → K)) (ℙ K (Fin 3 → K))
    (by rw [order_PG]; exact hK)
  rwa [order_PG] at h

/-- Sanity: on a complete graph one move is needed and one move is enough. -/
theorem sanity_complete {V : Type*} [Nonempty V] :
    IsLeast {n | DominatorWins (⊤ : SimpleGraph V) n ∅} 1 := by
  obtain ⟨z⟩ := ‹Nonempty V›
  constructor
  · refine Or.inr ⟨z, by rintro ⟨x, hx, _⟩; exact hx, fun y _ v => ⟨y, Set.mem_insert _ _, ?_⟩⟩
    by_cases h : y = v
    · exact Or.inl h
    · exact Or.inr h
  · intro n hn
    rcases n with _ | n
    · obtain ⟨x, hx, _⟩ := hn z
      exact hx.elim
    · omega

/-- Sanity: on the graph without edges every vertex has to be selected (here: three vertices). -/
theorem sanity_empty : ¬ DominatorWins (⊥ : SimpleGraph (Fin 3)) 2 ∅ := by
  rintro (h | ⟨z, _, h⟩)
  · obtain ⟨x, hx, _⟩ := h 0; exact hx.elim
  · rcases h z (Or.inl rfl) with h | ⟨w, _, h⟩
    · have key : ∀ v, v = z := fun v => by
        obtain ⟨x, hx, hxv⟩ := h v
        rcases hxv with rfl | hxv
        · simpa using hx
        · exact hxv.elim
      exact absurd ((key 0).trans (key 1).symm) (by decide)
    · have key : ∀ v, v = w ∨ v = z := fun v => by
        obtain ⟨x, hx, hxv⟩ := h w (Or.inl rfl) v
        rcases hxv with rfl | hxv
        · simpa using hx
        · exact hxv.elim
      have h0 := key 0; have h1 := key 1; have h2 := key 2
      clear key h
      revert h0 h1 h2 ; clear * -
      revert w z; decide

end IndicatedDomination
