/-
The indicated domination number of the incidence graph of a projective plane of order q ≥ 4
(Question 5.3 of arXiv:2611.38026). Statement and bridge to Mathlib.
Found and written with AI assistance (Claude, Anthropic).
-/
module

public import Mathlib.Combinatorics.Configuration
public import Mathlib.Combinatorics.SimpleGraph.Basic
public import Mathlib.Order.Nat
public import PlaneGame

set_option linter.unusedSectionVars false

@[expose] public section

universe u v

namespace IndicatedDomination

/-- `z` is dominated by the selected vertices `X`: it is selected or has a selected neighbour. -/
def Dominated {V : Type u} (G : SimpleGraph V) (X : Set V) (z : V) : Prop :=
  ∃ x ∈ X, x = z ∨ G.Adj x z

/-- `X` is the set of selected vertices. Dominator can force the indicated domination game on `G`
to end within `n` further moves. The game has ended if every vertex is dominated. Otherwise, in one
move, Dominator indicates an undominated vertex `z` and Staller selects a vertex `y` of `N[z]`. -/
def DominatorWins {V : Type u} (G : SimpleGraph V) : ℕ → Set V → Prop
  | 0, X => ∀ z, Dominated G X z
  | n + 1, X => (∀ z, Dominated G X z) ∨
      ∃ z, ¬ Dominated G X z ∧ ∀ y, y = z ∨ G.Adj z y → DominatorWins G n (insert y X)

/-- The indicated domination number: the least `n` such that Dominator can force the game, started
with no vertex selected, to end within `n` moves. -/
noncomputable def indicatedDominationNumber {V : Type u} (G : SimpleGraph V) : ℕ :=
  sInf {n | DominatorWins G n ∅}

/-- The incidence graph of points `P` and lines `L`: a point and a line are adjacent if the point
is on the line; there are no other edges. -/
def incidenceGraph (P : Type u) (L : Type v) [Membership P L] : SimpleGraph (P ⊕ L) where
  Adj
    | .inl p, .inr l => p ∈ l
    | .inr l, .inl p => p ∈ l
    | _, _ => False
  symm := ⟨by rintro (p | l) (p' | l') h <;> exact h⟩
  loopless := ⟨by rintro (p | l) h <;> exact h⟩

/-! ### Bridge -/

open IndicatedPlane Configuration

section
variable {P : Type u} {L : Type v} [Membership P L] [Fintype P] [Fintype L]

abbrev Inc (P : Type u) (L : Type v) [Membership P L] : P → L → Prop := fun p l => p ∈ l

/-- The selected vertices as a set of points and a set of lines. -/
def sel (S : Finset P) (T : Finset L) : Set (P ⊕ L) :=
  {x | Sum.elim (fun p => p ∈ S) (fun l => l ∈ T) x}

theorem dominated_inl (S : Finset P) (T : Finset L) (p : P) :
    Dominated (incidenceGraph P L) (sel S T) (.inl p) ↔ p ∈ dom (Inc P L) S T := by
  rw [mem_dom]
  constructor
  · rintro ⟨x | l, hx, h⟩
    · rcases h with h | h
      · cases h; exact Or.inl hx
      · exact h.elim
    · rcases h with h | h
      · cases h
      · exact Or.inr ⟨l, hx, h⟩
  · rintro (h | ⟨l, hl, h⟩)
    · exact ⟨.inl p, h, Or.inl rfl⟩
    · exact ⟨.inr l, hl, Or.inr h⟩

theorem dominated_inr (S : Finset P) (T : Finset L) (l : L) :
    Dominated (incidenceGraph P L) (sel S T) (.inr l) ↔ l ∈ dom (Fl (Inc P L)) T S := by
  rw [mem_dom]
  constructor
  · rintro ⟨x | l', hx, h⟩
    · rcases h with h | h
      · cases h
      · exact Or.inr ⟨x, hx, h⟩
    · rcases h with h | h
      · cases h; exact Or.inl hx
      · exact h.elim
  · rintro (h | ⟨p, hp, h⟩)
    · exact ⟨.inr l, h, Or.inl rfl⟩
    · exact ⟨.inl p, hp, Or.inr h⟩

open scoped Classical in
theorem sel_insert_inl (S : Finset P) (T : Finset L) (p : P) :
    insert (Sum.inl p) (sel S T) = sel (insert p S) T := by
  ext (x | l) <;> simp [sel]

open scoped Classical in
theorem sel_insert_inr (S : Finset P) (T : Finset L) (l : L) :
    insert (Sum.inr l) (sel S T) = sel S (insert l T) := by
  ext (x | l) <;> simp [sel]

theorem over_iff (S : Finset P) (T : Finset L) :
    (∀ z, Dominated (incidenceGraph P L) (sel S T) z) ↔
      (∀ p, p ∈ dom (Inc P L) S T) ∧ ∀ l, l ∈ dom (Fl (Inc P L)) T S := by
  rw [Sum.forall]
  simp only [dominated_inl, dominated_inr]

theorem dominatorWins_iff : ∀ n (S : Finset P) (T : Finset L),
    DominatorWins (incidenceGraph P L) n (sel S T) ↔ Win (Inc P L) n S T := by
  intro n
  induction n with
  | zero => intro S T; exact over_iff S T
  | succ n ih =>
    intro S T
    simp only [DominatorWins, Win]
    rw [over_iff, Sum.exists]
    refine or_congr Iff.rfl (or_congr (exists_congr fun p => ?_) (exists_congr fun l => ?_))
    · rw [dominated_inl, Sum.forall]
      refine and_congr Iff.rfl (and_congr ?_ ?_)
      · constructor
        · intro h
          have := h p (Or.inl rfl)
          rwa [sel_insert_inl, ih] at this
        · rintro h x (hx | hx)
          · cases hx; rwa [sel_insert_inl, ih]
          · exact hx.elim
      · constructor
        · intro h l hl
          have := h l (Or.inr hl)
          rwa [sel_insert_inr, ih] at this
        · rintro h l (hl | hl)
          · cases hl
          · rw [sel_insert_inr, ih]; exact h l hl
    · rw [dominated_inr, Sum.forall]
      refine and_congr Iff.rfl ?_
      rw [and_comm]
      refine and_congr ?_ ?_
      · constructor
        · intro h
          have := h l (Or.inl rfl)
          rwa [sel_insert_inr, ih] at this
        · rintro h x (hx | hx)
          · cases hx; rwa [sel_insert_inr, ih]
          · exact hx.elim
      · constructor
        · intro h p hp
          have := h p (Or.inr hp)
          rwa [sel_insert_inl, ih] at this
        · rintro h p (hp | hp)
          · cases hp
          · rw [sel_insert_inl, ih]; exact h p hp

open scoped Classical in
theorem plane_of_projectivePlane [ProjectivePlane P L] :
    Plane (Inc P L) (ProjectivePlane.order P L) where
  lines p := by
    have := ProjectivePlane.lineCount_eq (L := L) p
    rw [lineCount, Nat.card_eq_fintype_card, Fintype.card_subtype] at this
    exact this
  points l := by
    have := ProjectivePlane.pointCount_eq (P := P) l
    rw [pointCount, Nat.card_eq_fintype_card, Fintype.card_subtype] at this
    exact this
  join _ _ h := ⟨HasLines.mkLine h, HasLines.mkLine_ax h⟩
  meet _ _ h := ⟨HasPoints.mkPoint h, HasPoints.mkPoint_ax h⟩
  uniq _ _ _ _ a b c d := Nondegenerate.eq_or_eq a b c d
  cardA := by rw [ProjectivePlane.card_points P L, sq]
  cardB := by rw [ProjectivePlane.card_lines P L, sq]

end

/-- **Main theorem.** For every finite projective plane of order `q ≥ 4`, `q² + q + 1` is the least
number of moves within which Dominator can force the indicated domination game on the incidence
graph to end. -/
theorem isLeast_dominatorWins (P : Type u) (L : Type v) [Membership P L]
    [Configuration.ProjectivePlane P L] [Finite P] [Finite L]
    (hq : 4 ≤ Configuration.ProjectivePlane.order P L) :
    IsLeast {n | DominatorWins (incidenceGraph P L) n ∅}
      (Configuration.ProjectivePlane.order P L ^ 2 + Configuration.ProjectivePlane.order P L + 1) := by
  cases nonempty_fintype P
  cases nonempty_fintype L
  have h := (plane_of_projectivePlane (P := P) (L := L)).value hq
  have he : (∅ : Set (P ⊕ L)) = sel ∅ ∅ := by ext (x | l) <;> simp [sel]
  rw [he, sq]
  simp only [dominatorWins_iff]
  exact h

/-- The indicated domination number of the incidence graph of a finite projective plane of order
`q ≥ 4` is `q² + q + 1`. -/
theorem indicatedDominationNumber_incidenceGraph (P : Type u) (L : Type v) [Membership P L]
    [Configuration.ProjectivePlane P L] [Finite P] [Finite L]
    (hq : 4 ≤ Configuration.ProjectivePlane.order P L) :
    indicatedDominationNumber (incidenceGraph P L) =
      Configuration.ProjectivePlane.order P L ^ 2 + Configuration.ProjectivePlane.order P L + 1 :=
  (isLeast_dominatorWins P L hq).csInf_eq

end IndicatedDomination
