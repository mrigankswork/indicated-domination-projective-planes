/-
Indicated domination on the incidence graph of a projective plane: combinatorial core.
Found and written with AI assistance (Claude, Anthropic).

Everything is stated for a relation `I : A → B → Prop` ("point is on line"); `Fl I` is the dual.
`Win I n S T`: with the points S and the lines T selected, Dominator can end the game within n more moves.
-/
module

public import Mathlib.Data.Fintype.Card
public import Mathlib.Data.Finset.Card
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

@[expose] public section

namespace IndicatedPlane

open Finset
open scoped Classical

set_option linter.unusedSectionVars false

universe u v

/-- The dual relation. -/
abbrev Fl {A : Type u} {B : Type v} (I : A → B → Prop) : B → A → Prop := fun b a => I a b

/-- A finite projective plane of order `q`, as a relation. -/
structure Plane {A : Type u} {B : Type v} [Fintype A] [Fintype B] (I : A → B → Prop) (q : ℕ) : Prop where
  lines : ∀ p, #{l | I p l} = q + 1
  points : ∀ l, #{p | I p l} = q + 1
  join : ∀ p p', p ≠ p' → ∃ l, I p l ∧ I p' l
  meet : ∀ l l', l ≠ l' → ∃ p, I p l ∧ I p l'
  uniq : ∀ p p' l l', I p l → I p' l → I p l' → I p' l' → p = p' ∨ l = l'
  cardA : Fintype.card A = q * q + q + 1
  cardB : Fintype.card B = q * q + q + 1

section
variable {A : Type u} {B : Type v} [Fintype A] [Fintype B] {I : A → B → Prop} {q : ℕ}

theorem Plane.dual (h : Plane I q) : Plane (Fl I) q where
  lines := h.points
  points := h.lines
  join := h.meet
  meet := h.join
  uniq := fun l l' p p' a b c d => (h.uniq p p' l l' a c b d).symm
  cardA := h.cardB
  cardB := h.cardA

/-- The lines through `x`. -/
noncomputable def star (I : A → B → Prop) (x : A) : Finset B := {l | I x l}

/-- The lines that meet `S`. -/
noncomputable def shadow (I : A → B → Prop) (S : Finset A) : Finset B := {l | ∃ x ∈ S, I x l}

/-- The dominated points when the points `S` and the lines `T` are selected;
`dom (Fl I) T S` are the dominated lines. -/
noncomputable def dom (I : A → B → Prop) (S : Finset A) (T : Finset B) : Finset A :=
  S ∪ shadow (Fl I) T

/-- Three different points of `S` are collinear. -/
def HasTri (I : A → B → Prop) (S : Finset A) : Prop :=
  ∃ x ∈ S, ∃ y ∈ S, ∃ z ∈ S, x ≠ y ∧ x ≠ z ∧ y ≠ z ∧ ∃ l, I x l ∧ I y l ∧ I z l

@[simp] theorem mem_star {x : A} {l : B} : l ∈ star I x ↔ I x l := by simp [star]
@[simp] theorem mem_shadow {S : Finset A} {l : B} : l ∈ shadow I S ↔ ∃ x ∈ S, I x l := by
  simp [shadow]
theorem mem_dom {S : Finset A} {T : Finset B} {x : A} :
    x ∈ dom I S T ↔ x ∈ S ∨ ∃ l ∈ T, I x l := by simp [dom]

/-! ### Counting -/

theorem Plane.card_star (h : Plane I q) (x : A) : #(star I x) = q + 1 := h.lines x

/-- A point outside `S` has at most `|S|` lines meeting `S`. -/
theorem Plane.star_inter (h : Plane I q) {x : A} {S : Finset A} (hx : x ∉ S) :
    #(star I x ∩ shadow I S) ≤ #S := by
  have hsub : star I x ∩ shadow I S ⊆ S.biUnion (fun y => ({l | I x l ∧ I y l} : Finset B)) := by
    intro l hl
    simp only [mem_inter, mem_star, mem_shadow] at hl
    obtain ⟨h1, y, hy, h2⟩ := hl
    simp only [mem_biUnion, mem_filter, mem_univ, true_and]
    exact ⟨y, hy, h1, h2⟩
  have := card_biUnion_le_card_mul S (fun y => ({l | I x l ∧ I y l} : Finset B)) 1 (by
    intro y hy
    rw [card_le_one]
    intro l hl l' hl'
    simp only [mem_filter, mem_univ, true_and] at hl hl'
    exact (h.uniq x y l l' hl.1 hl.2 hl'.1 hl'.2).resolve_left (fun e => hx (e ▸ hy)))
  have := card_le_card hsub
  omega

/-- The same with a gain of one if `x` is collinear with two points of `S`. -/
theorem Plane.star_inter' (h : Plane I q) {x y z : A} {S : Finset A} (hx : x ∉ S) (hy : y ∈ S)
    (hz : z ∈ S) (hyz : y ≠ z) {l : B} (hxl : I x l) (hyl : I y l) (hzl : I z l) :
    #(star I x ∩ shadow I S) + 1 ≤ #S := by
  have hsub : star I x ∩ shadow I S ⊆ star I x ∩ shadow I (S.erase z) := by
    intro m hm
    simp only [mem_inter, mem_star, mem_shadow, mem_erase] at hm ⊢
    obtain ⟨h1, w, hw, h2⟩ := hm
    refine ⟨h1, ?_⟩
    by_cases hwz : w = z
    · subst hwz
      have : l = m := (h.uniq x w l m hxl hzl h1 h2).resolve_left (fun e => hx (e ▸ hw))
      exact ⟨y, ⟨hyz, hy⟩, this ▸ hyl⟩
    · exact ⟨w, ⟨hwz, hw⟩, h2⟩
  have h1 := card_le_card hsub
  have h2 := h.star_inter (S := S.erase z) (x := x) (fun hh => hx (mem_of_mem_erase hh))
  have h3 := card_erase_of_mem hz
  have h4 : 0 < #S := card_pos.mpr ⟨z, hz⟩
  omega

theorem shadow_insert_eq (x : A) (S : Finset A) :
    shadow I (insert x S) = star I x ∪ shadow I S := by
  ext l; simp

theorem Plane.card_shadow_insert (h : Plane I q) (x : A) (S : Finset A) :
    #(shadow I (insert x S)) + #(star I x ∩ shadow I S) = q + 1 + #(shadow I S) := by
  rw [shadow_insert_eq, card_union_add_card_inter, h.card_star]

/-- Bonferroni: `s` points meet at least `s(q+1) - s(s-1)/2` lines. -/
theorem Plane.bonf (h : Plane I q) (S : Finset A) :
    2 * #S * (q + 1) + #S ≤ 2 * #(shadow I S) + #S * #S := by
  induction S using Finset.induction_on with
  | empty => simp
  | insert x S hx ih =>
    have h1 := h.card_shadow_insert x S
    have h2 := h.star_inter hx
    rw [card_insert_of_notMem hx]
    nlinarith

/-- Bonferroni with a gain of one if three of the points are collinear. -/
theorem Plane.bonf' (h : Plane I q) (S : Finset A) (hT : HasTri I S) :
    2 * #S * (q + 1) + #S + 2 ≤ 2 * #(shadow I S) + #S * #S := by
  induction S using Finset.induction_on with
  | empty => obtain ⟨x, hx, _⟩ := hT; simp at hx
  | insert x S hx ih =>
    have h1 := h.card_shadow_insert x S
    have h2 := h.star_inter hx
    rw [card_insert_of_notMem hx]
    by_cases hS : HasTri I S
    · have := ih hS
      nlinarith
    · have key : ∃ y ∈ S, ∃ z ∈ S, y ≠ z ∧ ∃ l, I x l ∧ I y l ∧ I z l := by
        obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc, l, hal, hbl, hcl⟩ := hT
        rw [mem_insert] at ha hb hc
        rcases ha with rfl | ha
        · have hb' := hb.resolve_left (Ne.symm hab)
          have hc' := hc.resolve_left (Ne.symm hac)
          exact ⟨b, hb', c, hc', hbc, l, hal, hbl, hcl⟩
        · rcases hb with rfl | hb
          · have hc' := hc.resolve_left (Ne.symm hbc)
            exact ⟨a, ha, c, hc', hac, l, hbl, hal, hcl⟩
          · rcases hc with rfl | hc
            · exact ⟨a, ha, b, hb, hab, l, hcl, hal, hbl⟩
            · exact absurd ⟨a, ha, b, hb, c, hc, hab, hac, hbc, l, hal, hbl, hcl⟩ hS
      obtain ⟨y, hy, z, hz, hyz, l, hxl, hyl, hzl⟩ := key
      have h3 := h.star_inter' hx hy hz hyz hxl hyl hzl
      have h4 := h.bonf S
      nlinarith

/-- If no three points of `S ∪ {x}` are collinear, at most `q + 1 - |S|` lines through `x` miss `S`. -/
theorem Plane.free (h : Plane I q) {x : A} {S : Finset A} (hx : x ∉ S)
    (hT : ¬ HasTri I (insert x S)) : #(star I x \ shadow I S) + #S ≤ q + 1 := by
  have hj : ∀ y, ∃ l, y ∈ S → I x l ∧ I y l := by
    intro y
    by_cases hy : y ∈ S
    · obtain ⟨l, hl⟩ := h.join x y (fun e => hx (e ▸ hy))
      exact ⟨l, fun _ => hl⟩
    · have : 0 < #(star I x) := by rw [h.card_star]; omega
      obtain ⟨l, _⟩ := card_pos.mp this
      exact ⟨l, fun hh => absurd hh hy⟩
  choose f hf using hj
  have h1 : #S ≤ #(star I x ∩ shadow I S) := by
    apply card_le_card_of_injOn f
    · intro y hy
      have := hf y hy
      simp only [coe_inter, Set.mem_inter_iff, mem_coe, mem_star, mem_shadow]
      exact ⟨this.1, y, hy, this.2⟩
    · intro y hy z hz hyz
      by_contra hne
      refine hT ⟨x, mem_insert_self _ _, y, mem_insert_of_mem hy, z, mem_insert_of_mem hz,
        fun e => hx (e ▸ hy), fun e => hx (e ▸ hz), hne, f y, (hf y hy).1, (hf y hy).2, ?_⟩
      rw [hyz]; exact (hf z hz).2
  have h2 := card_sdiff_add_card_inter (star I x) (shadow I S)
  rw [h.card_star] at h2
  omega

/-- Lemma 2: an arc of `q ≥ 4` points has at most two extending points. -/
theorem Plane.ext_le_two (h : Plane I q) (hq : 4 ≤ q) {S : Finset A} (hS : #S = q)
    (hT : ¬ HasTri I S) : #({x | x ∉ S ∧ ¬ HasTri I (insert x S)} : Finset A) ≤ 2 := by
  by_contra hcon
  rw [not_le, two_lt_card] at hcon
  obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc⟩ := hcon
  simp only [mem_filter, mem_univ, true_and] at ha hb hc
  -- the points of `S` on the line through two extending points
  let F : A → A → Finset A := fun m m' => S.filter (fun s => ∃ l, I s l ∧ I m l ∧ I m' l)
  have hF : ∀ m m', m ≠ m' → m ∉ S → ¬ HasTri I (insert m S) → #(F m m') ≤ 1 := by
    intro m m' hmm hm hmT
    rw [card_le_one]
    intro s hs t ht
    simp only [F, mem_filter] at hs ht
    obtain ⟨hs, l, hl1, hl2, hl3⟩ := hs
    obtain ⟨ht, l', hl1', hl2', hl3'⟩ := ht
    have : l = l' := (h.uniq m m' l l' hl2 hl3 hl2' hl3').resolve_left hmm
    subst this
    by_contra hst
    exact hmT ⟨m, mem_insert_self _ _, s, mem_insert_of_mem hs, t, mem_insert_of_mem ht,
      fun e => hm (e ▸ hs), fun e => hm (e ▸ ht), hst, l, hl2, hl1, hl1'⟩
  have hsub : S ⊆ F a b ∪ (F a c ∪ F b c) := by
    intro s hs
    by_contra hno
    simp only [F, mem_union, mem_filter, not_or, not_and, not_exists] at hno
    obtain ⟨n1, n2, n3⟩ := hno
    have hne : ∀ m, m ∉ S → s ≠ m := fun m hm e => hm (e ▸ hs)
    obtain ⟨la, hla1, hla2⟩ := h.join s a (hne a ha.1)
    obtain ⟨lb, hlb1, hlb2⟩ := h.join s b (hne b hb.1)
    obtain ⟨lc, hlc1, hlc2⟩ := h.join s c (hne c hc.1)
    have e1 : la ≠ lb := by rintro rfl; exact n1 hs la hla1 hla2 hlb2
    have e2 : la ≠ lc := by rintro rfl; exact n2 hs la hla1 hla2 hlc2
    have e3 : lb ≠ lc := by rintro rfl; exact n3 hs lb hlb1 hlb2 hlc2
    have hfree : ∀ m l, I s l → I m l → m ∉ S → ¬ HasTri I (insert m S) →
        l ∈ star I s \ shadow I (S.erase s) := by
      intro m l h1 h2 h3 h4
      simp only [mem_sdiff, mem_star, mem_shadow, mem_erase, not_exists, not_and]
      refine ⟨h1, ?_⟩
      rintro t ⟨hts, ht⟩ h5
      exact h4 ⟨m, mem_insert_self _ _, s, mem_insert_of_mem hs, t, mem_insert_of_mem ht,
        fun e => h3 (e ▸ hs), fun e => h3 (e ▸ ht), Ne.symm hts, l, h2, h1, h5⟩
    have hthree : 2 < #(star I s \ shadow I (S.erase s)) := by
      rw [two_lt_card]
      exact ⟨la, hfree a la hla1 hla2 ha.1 ha.2, lb, hfree b lb hlb1 hlb2 hb.1 hb.2,
        lc, hfree c lc hlc1 hlc2 hc.1 hc.2, e1, e2, e3⟩
    have hfr := h.free (x := s) (S := S.erase s) (by simp) (by rwa [insert_erase hs])
    have := card_erase_of_mem hs
    omega
  have h1 := card_le_card hsub
  have h2 := card_union_le (F a b) (F a c ∪ F b c)
  have h3 := card_union_le (F a c) (F b c)
  have h4 := hF a b hab ha.1 ha.2
  have h5 := hF a c hac ha.1 ha.2
  have h6 := hF b c hbc hb.1 hb.2
  omega

end
end IndicatedPlane
