/-
The main theorem restated without Mathlib's plane class: a bare incidence relation with the textbook
axioms (two points have a common line, two lines a common point, uniqueness, a quadrangle), one line
with q + 1 points, q ≥ 4, and any graph with the incidence adjacency.
Written by the referee instance (Claude, Anthropic) as a test of the main statement.
-/
module

public import PlaneStatement
import Mathlib.Tactic.Push

@[expose] public section

universe u v

open Configuration

namespace IndicatedDomination

/-- Textbook plane, any relation, textbook quadrangle axiom, any incidence graph given by its
adjacency, no Mathlib class in the statement. -/
theorem textbook {P : Type u} {L : Type v} [Finite P] [Finite L] (I : P → L → Prop)
    (join : ∀ a b : P, a ≠ b → ∃ l, I a l ∧ I b l)
    (meet : ∀ l m : L, l ≠ m → ∃ a, I a l ∧ I a m)
    (uniq : ∀ a b l m, a ≠ b → I a l → I b l → I a m → I b m → l = m)
    (quad : ∃ a b c d : P, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      ∀ l, ¬ (I a l ∧ I b l ∧ I c l) ∧ ¬ (I a l ∧ I b l ∧ I d l) ∧
        ¬ (I a l ∧ I c l ∧ I d l) ∧ ¬ (I b l ∧ I c l ∧ I d l))
    (q : ℕ) (hq : 4 ≤ q) (l₀ : L) (hl₀ : Nat.card {a // I a l₀} = q + 1)
    (G : SimpleGraph (P ⊕ L))
    (hPP : ∀ a b, ¬ G.Adj (.inl a) (.inl b)) (hLL : ∀ a b, ¬ G.Adj (.inr a) (.inr b))
    (hPL : ∀ a l, G.Adj (.inl a) (.inr l) ↔ I a l) :
    IsLeast {n | DominatorWins G n ∅} (q ^ 2 + q + 1) := by
  obtain ⟨a, b, c, d, hab, hac, had, hbc, hbd, hcd, hh⟩ := quad
  choose jn hj1 hj2 using join
  choose mt hm1 hm2 using meet
  let _ : Membership P L := ⟨fun l p => I p l⟩
  have memI : ∀ (p : P) (l : L), p ∈ l ↔ I p l := fun _ _ => Iff.rfl
  have e1 : ∀ l : L, ∃ p : P, p ∉ l := by
    intro l
    by_contra hn
    push Not at hn
    exact (hh l).1 ⟨hn a, hn b, hn c⟩
  have e2 : ∀ p : P, ∃ l : L, p ∉ l := by
    intro p
    by_contra hn
    push Not at hn
    by_cases hp : p = a
    · subst hp
      exact (hh (jn b c hbc)).1 ⟨hn _, hj1 _ _ hbc, hj2 _ _ hbc⟩
    · have := uniq p a (jn a b hab) (jn a c hac) hp (hn _) (hj1 _ _ hab) (hn _) (hj1 _ _ hac)
      exact (hh (jn a b hab)).1 ⟨hj1 _ _ hab, hj2 _ _ hab, this ▸ hj2 _ _ hac⟩
  let _ : ProjectivePlane P L :=
    { exists_point := e1
      exists_line := e2
      eq_or_eq := fun {x y l m} h1 h2 h3 h4 => or_iff_not_imp_left.2 fun h => uniq x y l m h h1 h2 h3 h4
      mkPoint := fun {l m} h => mt l m h
      mkPoint_ax := fun {l m} h => ⟨hm1 l m h, hm2 l m h⟩
      mkLine := fun {x y} h => jn x y h
      mkLine_ax := fun {x y} h => ⟨hj1 x y h, hj2 x y h⟩
      exists_config := ⟨d, a, b, jn c d hcd, jn a b hab, jn a c hac,
        fun h => (hh _).2.1 ⟨hj1 a b hab, hj2 a b hab, h⟩,
        fun h => (hh _).2.2.1 ⟨hj1 a c hac, hj2 a c hac, h⟩,
        fun h => (hh _).2.2.1 ⟨h, hj1 c d hcd, hj2 c d hcd⟩,
        hj1 a b hab, hj1 a c hac,
        fun h => (hh _).2.2.2 ⟨h, hj1 c d hcd, hj2 c d hcd⟩,
        hj2 a b hab,
        fun h => (hh _).1 ⟨hj1 a c hac, h, hj2 a c hac⟩⟩ }
  have ho : ProjectivePlane.order P L = q := by
    have h := ProjectivePlane.pointCount_eq (P := P) l₀
    have h' : pointCount P l₀ = q + 1 := hl₀
    omega
  have hG : G = incidenceGraph P L := by
    ext x y
    rcases x with x | x <;> rcases y with y | y
    · exact iff_of_false (hPP x y) (fun h => h)
    · exact hPL x y
    · exact (G.adj_comm _ _).trans (hPL y x)
    · exact iff_of_false (hLL x y) (fun h => h)
  have h := isLeast_dominatorWins P L (ho ▸ hq)
  rw [ho] at h
  rw [hG]
  exact h

end IndicatedDomination
