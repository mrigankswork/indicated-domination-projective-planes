/-
Indicated domination on the incidence graph of a projective plane: the game.
Found and written with AI assistance (Claude, Anthropic).
-/
module

public import PlaneCore
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Push

@[expose] public section

namespace IndicatedPlane

open Finset
open scoped Classical

set_option linter.unusedSectionVars false

universe u v

section
variable {A : Type u} {B : Type v} [Fintype A] [Fintype B]

/-- With the points `S` and the lines `T` selected, Dominator can end the game within `n` more moves.
A move: Dominator indicates an undominated point or line, Staller selects it or one of its neighbours. -/
def Win (I : A → B → Prop) : ℕ → Finset A → Finset B → Prop
  | 0, S, T => (∀ p, p ∈ dom I S T) ∧ ∀ l, l ∈ dom (Fl I) T S
  | n + 1, S, T => ((∀ p, p ∈ dom I S T) ∧ ∀ l, l ∈ dom (Fl I) T S) ∨
      (∃ p, p ∉ dom I S T ∧ Win I n (insert p S) T ∧ ∀ l, I p l → Win I n S (insert l T)) ∨
      (∃ l, l ∉ dom (Fl I) T S ∧ Win I n S (insert l T) ∧ ∀ p, I p l → Win I n (insert p S) T)

variable {I : A → B → Prop} {q : ℕ}

theorem Win.dual : ∀ n S T, Win I n S T → Win (Fl I) n T S
  | 0, _, _, h => ⟨h.2, h.1⟩
  | n + 1, S, T, h => by
    rcases h with h | ⟨p, hp, h1, h2⟩ | ⟨l, hl, h1, h2⟩
    · exact Or.inl ⟨h.2, h.1⟩
    · exact Or.inr (Or.inr ⟨p, hp, Win.dual n _ _ h1, fun l hl => Win.dual n _ _ (h2 l hl)⟩)
    · exact Or.inr (Or.inl ⟨l, hl, Win.dual n _ _ h1, fun p hp => Win.dual n _ _ (h2 p hp)⟩)

theorem shadow_mono {S S' : Finset A} (h : S ⊆ S') : shadow I S ⊆ shadow I S' := by
  intro l hl
  rw [mem_shadow] at hl ⊢
  obtain ⟨x, hx, hl⟩ := hl
  exact ⟨x, h hx, hl⟩

theorem dom_mono {S S' : Finset A} {T T' : Finset B} (h : S ⊆ S') (h' : T ⊆ T') :
    dom I S T ⊆ dom I S' T' :=
  union_subset_union h (shadow_mono h')

theorem card_compl_le {D D' : Finset A} (h : D ⊆ D') : #D'ᶜ ≤ #Dᶜ :=
  card_le_card (compl_subset_compl.mpr h)

theorem card_compl_lt {D D' : Finset A} (h : D ⊆ D') {x : A} (hx : x ∉ D) (hx' : x ∈ D') :
    #D'ᶜ + 1 ≤ #Dᶜ := by
  apply card_lt_card
  refine ⟨compl_subset_compl.mpr h, fun hh => ?_⟩
  have := hh (mem_compl.mpr hx)
  exact (mem_compl.mp this) hx'

theorem card_compl_pos {D : Finset A} {x : A} (hx : x ∉ D) : 1 ≤ #Dᶜ :=
  card_pos.mpr ⟨x, mem_compl.mpr hx⟩

theorem mem_of_card_compl {D : Finset A} (h : #Dᶜ = 0) (x : A) : x ∈ D := by
  by_contra hx
  have := card_compl_pos hx
  omega

/-- (1.2): the game ends within as many moves as there are undominated vertices, whatever is played. -/
theorem win_of_card : ∀ n (S : Finset A) (T : Finset B),
    #(dom I S T)ᶜ + #(dom (Fl I) T S)ᶜ ≤ n → Win I n S T
  | 0, S, T, h => ⟨mem_of_card_compl (by omega), mem_of_card_compl (by omega)⟩
  | n + 1, S, T, h => by
    by_cases hp : ∃ p, p ∉ dom I S T
    · obtain ⟨p, hp⟩ := hp
      refine Or.inr (Or.inl ⟨p, hp, win_of_card n _ _ ?_, fun l hl => win_of_card n _ _ ?_⟩)
      · have h1 := card_compl_lt (dom_mono (I := I) (subset_insert p S) (subset_refl T)) hp
          (mem_dom.mpr (Or.inl (mem_insert_self _ _)))
        have h2 := card_compl_le (dom_mono (I := Fl I) (subset_refl T) (subset_insert p S))
        omega
      · have h1 := card_compl_lt (dom_mono (I := I) (subset_refl S) (subset_insert l T)) hp
          (mem_dom.mpr (Or.inr ⟨l, mem_insert_self _ _, hl⟩))
        have h2 := card_compl_le (dom_mono (I := Fl I) (subset_insert l T) (subset_refl S))
        omega
    · push Not at hp
      by_cases hl : ∃ l, l ∉ dom (Fl I) T S
      · obtain ⟨l, hl⟩ := hl
        refine Or.inr (Or.inr ⟨l, hl, win_of_card n _ _ ?_, fun p hpl => win_of_card n _ _ ?_⟩)
        · have h1 := card_compl_lt (dom_mono (I := Fl I) (subset_insert l T) (subset_refl S)) hl
            (mem_dom.mpr (Or.inl (mem_insert_self _ _)))
          have h2 := card_compl_le (dom_mono (I := I) (subset_refl S) (subset_insert l T))
          omega
        · have h1 := card_compl_lt (dom_mono (I := Fl I) (subset_refl T) (subset_insert p S)) hl
            (mem_dom.mpr (Or.inr ⟨p, mem_insert_self _ _, hpl⟩))
          have h2 := card_compl_le (dom_mono (I := I) (subset_insert p S) (subset_refl T))
          omega
      · push Not at hl
        exact Or.inl ⟨hp, hl⟩

/-- Lines not dominated, plus selected lines without a selected point, plus lines meeting `S`: all. -/
theorem Plane.count_lines (h : Plane I q) (S : Finset A) (T : Finset B) :
    #(dom (Fl I) T S)ᶜ + #(T \ shadow I S) + #(shadow I S) = q * q + q + 1 := by
  have h1 := card_sdiff_add_card T (shadow I S)
  have h2 := card_compl_add_card (dom (Fl I) T S)
  rw [h.cardB] at h2
  have h3 : dom (Fl I) T S = T ∪ shadow I S := rfl
  rw [← h3] at h1
  omega

theorem Plane.count_points (h : Plane I q) (S : Finset A) (T : Finset B) :
    #(dom I S T)ᶜ + #(dom I S T) = q * q + q + 1 := by
  rw [card_compl_add_card, h.cardA]

/-- Lemma 1* (Dominator indicates undominated lines that contain an undominated point). With
`s = |S| = q - m`: if at most `n` lines are undominated and
`|U| + |W| + b ≤ n + m(m+1)/2`, Dominator can end the game within `n` moves. -/
theorem Plane.lineStrategy (h : Plane I q) : ∀ n m (S : Finset A) (T : Finset B),
    #S + m = q → #(dom (Fl I) T S)ᶜ ≤ n →
    2 * (#(dom I S T)ᶜ + #(dom (Fl I) T S)ᶜ + #(T \ shadow I S)) ≤ 2 * n + m * (m + 1) →
    Win I n S T := by
  intro n
  induction n with
  | zero =>
    intro m S T hm hw hU
    apply win_of_card
    by_contra hcon
    -- no line is undominated; a point of U would have `q + 1` lines, each meeting `S`
    have hU' : 0 < #(dom I S T)ᶜ := by omega
    obtain ⟨p, hp⟩ := card_pos.mp hU'
    rw [mem_compl, mem_dom, not_or] at hp
    have hsub : star I p ⊆ star I p ∩ shadow I S := by
      intro l hl
      rw [mem_inter]
      refine ⟨hl, ?_⟩
      have hd := mem_of_card_compl (D := dom (Fl I) T S) (by omega) l
      rw [mem_dom] at hd
      rcases hd with hd | ⟨x, hx, hxl⟩
      · exact absurd ⟨l, hd, mem_star.mp hl⟩ hp.2
      · exact mem_shadow.mpr ⟨x, hx, hxl⟩
    have h1 := card_le_card hsub
    have h2 := h.star_inter hp.1
    rw [h.card_star] at h1
    omega
  | succ k ih =>
    intro m S T hm hw hU
    rcases Nat.eq_zero_or_pos m with rfl | hmpos
    · exact win_of_card _ _ _ (by omega)
    by_cases hex : ∃ l, l ∉ dom (Fl I) T S ∧ ∃ p, p ∉ dom I S T ∧ I p l
    · obtain ⟨l, hl, p, hp, hpl⟩ := hex
      refine Or.inr (Or.inr ⟨l, hl, ?_, fun x hxl => ?_⟩)
      · have h1 := card_compl_lt (dom_mono (I := Fl I) (subset_insert l T) (subset_refl S)) hl
          (mem_dom.mpr (Or.inl (mem_insert_self _ _)))
        have h2 := card_compl_lt (dom_mono (I := I) (subset_refl S) (subset_insert l T)) hp
          (mem_dom.mpr (Or.inr ⟨l, mem_insert_self _ _, hpl⟩))
        have h3 : #(insert l T \ shadow I S) ≤ #(T \ shadow I S) + 1 := by
          refine (card_le_card ?_).trans (card_insert_le l (T \ shadow I S))
          intro y hy
          simp only [mem_sdiff, mem_insert] at hy ⊢
          exact hy.1.imp_right (fun hT => ⟨hT, hy.2⟩)
        exact ih m S _ hm (by omega) (by omega)
      · have hxS : x ∉ S := fun hx => hl (mem_dom.mpr (Or.inr ⟨x, hx, hxl⟩))
        have h1 := card_compl_lt (dom_mono (I := Fl I) (subset_refl T) (subset_insert x S)) hl
          (mem_dom.mpr (Or.inr ⟨x, mem_insert_self _ _, hxl⟩))
        have h2 := card_compl_le (dom_mono (I := I) (subset_insert x S) (subset_refl T))
        have h3 := h.card_shadow_insert x S
        have h4 := h.star_inter hxS
        have h5 := h.count_lines S T
        have h6 := h.count_lines (insert x S) T
        have h7 := card_insert_of_notMem hxS
        obtain ⟨m, rfl⟩ : ∃ m', m = m' + 1 := ⟨m - 1, by omega⟩
        refine ih m (insert x S) T (by omega) (by omega) ?_
        nlinarith
    · apply win_of_card
      by_cases hU' : #(dom I S T)ᶜ = 0
      · omega
      exfalso
      obtain ⟨p, hp⟩ := card_pos.mp (Nat.pos_of_ne_zero hU')
      rw [mem_compl] at hp
      have hp' := hp
      rw [mem_dom, not_or] at hp'
      have hsub : star I p ⊆ star I p ∩ shadow I S := by
        intro l hl
        rw [mem_inter]
        refine ⟨hl, ?_⟩
        by_contra hno
        refine hex ⟨l, fun hd => ?_, p, hp, mem_star.mp hl⟩
        rw [mem_dom] at hd
        rcases hd with hd | ⟨x, hx, hxl⟩
        · exact hp'.2 ⟨l, hd, mem_star.mp hl⟩
        · exact hno (mem_shadow.mpr ⟨x, hx, hxl⟩)
      have h1 := card_le_card hsub
      have h2 := h.star_inter hp'.1
      rw [h.card_star] at h1
      omega

/-- Section 4(a): `q` lines are selected, at most `q` points, and `K + a ≥ 1`. -/
theorem Plane.caseA (h : Plane I q) (hq : 1 ≤ q) {n : ℕ} {S : Finset A} {T : Finset B}
    (hn : n + #S + #T = q * q + q + 1) (hT : #T = q) (hS : #S ≤ q)
    (hd : q * q + 3 * q + 2 ≤ 2 * #(dom I S T)) : Win I n S T := by
  obtain ⟨m, hm⟩ : ∃ m, #S + m = q := ⟨q - #S, by omega⟩
  have h1 := h.count_lines S T
  have h2 := h.count_points S T
  have h3 := h.bonf S
  apply h.lineStrategy n m S T hm
  · rcases Nat.eq_zero_or_pos #S with h0 | h0
    · have h4 : #T ≤ #(dom (Fl I) T S) := card_le_card subset_union_left
      have h5 := h.dual.count_points T S
      omega
    · generalize #S = s at *
      generalize #(shadow I S) = c at *
      obtain ⟨s, rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
      subst hm
      nlinarith
  · subst hm
    nlinarith

theorem arith_W {q k s m c w b : ℕ} (hm : s + m = q) (hs : 2 ≤ s)
    (hn : k + s + (q + 1) = q * q + q + 1) (h4 : w + b + c = q * q + q + 1)
    (h6 : 2 * s * (q + 1) + s ≤ 2 * c + s * s) : w ≤ k := by
  obtain ⟨s, rfl⟩ : ∃ s', s = s' + 2 := ⟨s - 2, by omega⟩
  subst hm
  have e1 := Nat.zero_le (s * s)
  have e2 := Nat.zero_le (s * m)
  linarith

theorem arith_M {q k s m c c' d u w b : ℕ} (hm : s + m = q) (hn : k + s + (q + 1) = q * q + q + 1)
    (h2 : 2 * (q + 1) * (q + 1) + (q + 1) + 2 ≤ 2 * c' + (q + 1) * (q + 1)) (h3 : c' ≤ d)
    (h4 : w + b + c = q * q + q + 1) (h5 : u + d = q * q + q + 1)
    (h6 : 2 * s * (q + 1) + s ≤ 2 * c + s * s) : 2 * (u + w + b) ≤ 2 * k + m * (m + 1) := by
  subst hm
  linarith

/-- Section 4: `q` lines and fewer than `q` points are selected. -/
theorem Plane.caseB (h : Plane I q) (hq : 4 ≤ q) {n : ℕ} {S : Finset A} {T : Finset B}
    (hn : n + #S + #T = q * q + q + 1) (hT : #T = q) (hS : #S < q) : Win I n S T := by
  by_cases hd : q * q + 3 * q + 2 ≤ 2 * #(dom I S T)
  · exact h.caseA (by omega) hn hT hS.le hd
  -- no three of the lines are concurrent
  have hb := h.dual.bonf T
  rw [hT] at hb
  have hsh : #(shadow (Fl I) T) ≤ #(dom I S T) := card_le_card subset_union_right
  have hTri : ¬ HasTri (Fl I) T := by
    intro ht
    have := h.dual.bonf' T ht
    rw [hT] at this
    nlinarith
  -- a point of U on no extending line
  have hgood : ∃ p, p ∉ dom I S T ∧ ∀ l, I p l → HasTri (Fl I) (insert l T) := by
    by_contra hcon
    push Not at hcon
    have hE := h.dual.ext_le_two hq hT hTri
    set E : Finset B := {l | l ∉ T ∧ ¬ HasTri (Fl I) (insert l T)} with hEdef
    have hsub : (dom I S T)ᶜ ⊆ E.biUnion (fun l => star (Fl I) l \ shadow (Fl I) T) := by
      intro p hp
      rw [mem_compl] at hp
      obtain ⟨l, hpl, hl⟩ := hcon p hp
      have hlT : l ∉ T := fun hlT => hp (mem_dom.mpr (Or.inr ⟨l, hlT, hpl⟩))
      rw [mem_biUnion]
      refine ⟨l, by simp [hEdef, hlT, hl], ?_⟩
      rw [mem_sdiff]
      exact ⟨mem_star.mpr hpl, fun hh => hp (mem_union_right _ hh)⟩
    have h1 := card_le_card hsub
    have h2 := card_biUnion_le_card_mul E (fun l => star (Fl I) l \ shadow (Fl I) T) 1 (by
      intro l hl
      simp only [hEdef, mem_filter, mem_univ, true_and] at hl
      have := h.dual.free hl.1 hl.2
      omega)
    have h3 := h.count_points S T
    nlinarith
  obtain ⟨p, hp, hpl⟩ := hgood
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by
    have : 0 < n := by nlinarith
    omega⟩
  refine Or.inr (Or.inl ⟨p, hp, ?_, fun l hl => ?_⟩)
  · -- Staller selects the indicated point
    have hpS : p ∉ S := fun hh => hp (mem_dom.mpr (Or.inl hh))
    have h1 := card_insert_of_notMem hpS
    have h2 := card_compl_lt (dom_mono (I := I) (subset_insert p S) (subset_refl T)) hp
      (mem_dom.mpr (Or.inl (mem_insert_self _ _)))
    have h3 := h.count_points S T
    have h4 := h.count_points (insert p S) T
    apply h.caseA (by omega) (by omega) hT (by omega)
    nlinarith
  · -- Staller selects a line through it
    have hlT : l ∉ T := fun hh => hp (mem_dom.mpr (Or.inr ⟨l, hh, hl⟩))
    have h1 := card_insert_of_notMem hlT
    have h2 := h.dual.bonf' _ (hpl l hl)
    rw [h1, hT] at h2
    have h3 : #(shadow (Fl I) (insert l T)) ≤ #(dom I S (insert l T)) :=
      card_le_card subset_union_right
    have h4 := h.count_lines S (insert l T)
    have h5 := h.count_points S (insert l T)
    have h6 := h.bonf S
    obtain ⟨m, hm⟩ : ∃ m, #S + m = q := ⟨q - #S, by omega⟩
    have hn' : k + #S + #(insert l T) = q * q + q + 1 := by omega
    apply h.lineStrategy k m S _ hm
    · -- at most `k` lines are undominated
      have h7 := h.dual.count_points (insert l T) S
      rcases Nat.lt_or_ge #S 2 with hs | hs
      · rcases Nat.lt_or_ge #S 1 with hs0 | hs1
        · have h8 : #(insert l T) ≤ #(dom (Fl I) (insert l T) S) := card_le_card subset_union_left
          omega
        · -- one point: at most two lines of `T` pass through it
          obtain ⟨x, rfl⟩ := card_eq_one.mp (show #S = 1 by omega)
          have h8 : #(T ∩ shadow I {x}) ≤ 2 := by
            by_contra hcon
            rw [not_le, two_lt_card] at hcon
            obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc⟩ := hcon
            simp only [mem_inter, mem_shadow, mem_singleton, exists_eq_left] at ha hb hc
            exact hTri ⟨a, ha.1, b, hb.1, c, hc.1, hab, hac, hbc, x, ha.2, hb.2, hc.2⟩
          have h9 := card_sdiff_add_card_inter T (shadow I {x})
          have h10 : #(T \ shadow I {x}) ≤ #(insert l T \ shadow I {x}) :=
            card_le_card (sdiff_subset_sdiff (subset_insert l T) (subset_refl _))
          simp only [card_singleton] at h6 hn
          nlinarith
      · rw [h1, hT] at hn'
        exact arith_W hm hs hn' h4 h6
    · rw [h1, hT] at hn'
      exact arith_M hm hn' h2 h3 h4 h5 h6

/-- Dominator indicates anything until `q` points or `q` lines are selected. -/
theorem Plane.win (h : Plane I q) (hq : 4 ≤ q) : ∀ n (S : Finset A) (T : Finset B),
    #S < q → #T < q → n + #S + #T = q * q + q + 1 → Win I n S T := by
  intro n
  induction n with
  | zero => intro S T hS hT hn; exfalso; nlinarith
  | succ k ih =>
    intro S T hS hT hn
    have hP : ∀ p, p ∉ S → Win I k (insert p S) T := by
      intro p hp
      have h1 := card_insert_of_notMem hp
      rcases Nat.lt_or_ge (#S + 1) q with hs | hs
      · exact ih _ _ (by omega) hT (by omega)
      · exact Win.dual _ _ _ (h.dual.caseB hq (n := k) (S := T) (T := insert p S)
          (by omega) (by omega) hT)
    have hL : ∀ l, l ∉ T → Win I k S (insert l T) := by
      intro l hl
      have h1 := card_insert_of_notMem hl
      rcases Nat.lt_or_ge (#T + 1) q with hs | hs
      · exact ih _ _ hS (by omega) (by omega)
      · exact h.caseB hq (by omega) (by omega) hS
    by_cases hp : ∃ p, p ∉ dom I S T
    · obtain ⟨p, hp⟩ := hp
      rw [mem_dom, not_or] at hp
      refine Or.inr (Or.inl ⟨p, by rw [mem_dom, not_or]; exact hp, hP p hp.1, fun l hl => hL l ?_⟩)
      exact fun hlT => hp.2 ⟨l, hlT, hl⟩
    · push Not at hp
      by_cases hl : ∃ l, l ∉ dom (Fl I) T S
      · obtain ⟨l, hl⟩ := hl
        rw [mem_dom, not_or] at hl
        refine Or.inr (Or.inr ⟨l, by rw [mem_dom, not_or]; exact hl, hL l hl.1, fun p hp => hP p ?_⟩)
        exact fun hpS => hl.2 ⟨p, hpS, hp⟩
      · push Not at hl
        exact Or.inl ⟨hp, hl⟩

/-- The easy lower bound: if Staller always selects points, every point has to be selected. -/
theorem Plane.lower (h : Plane I q) : ∀ n (S : Finset A), Win I n S ∅ → q * q + q + 1 ≤ n + #S := by
  have hfull : ∀ S : Finset A, (∀ p, p ∈ dom I S (∅ : Finset B)) → q * q + q + 1 ≤ #S := by
    intro S hS
    have : S = univ := by
      ext p
      have := hS p
      rw [mem_dom] at this
      simpa using this
    rw [this, card_univ, h.cardA]
  intro n
  induction n with
  | zero => intro S hS; have := hfull S hS.1; omega
  | succ k ih =>
    intro S hS
    rcases hS with hS | ⟨p, _, hS, _⟩ | ⟨l, _, _, hS⟩
    · have := hfull S hS.1; omega
    · have h1 := ih _ hS
      have h2 := card_insert_le p S
      omega
    · have : 0 < #(star (Fl I) l) := by rw [h.dual.card_star]; omega
      obtain ⟨p, hp⟩ := card_pos.mp this
      have h1 := ih _ (hS p ((mem_star (I := Fl I)).mp hp))
      have h2 := card_insert_le p S
      omega

/-- For every projective plane of order `q ≥ 4`, the value of the game is `q² + q + 1`. -/
theorem Plane.value (h : Plane I q) (hq : 4 ≤ q) :
    IsLeast {n | Win I n ∅ ∅} (q * q + q + 1) := by
  constructor
  · exact h.win hq _ _ _ (by simp; omega) (by simp; omega) (by simp)
  · intro n hn
    simpa using h.lower n ∅ hn

end
end IndicatedPlane
