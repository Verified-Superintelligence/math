module
public import Mathlib

/-!
# Challenge: union-free families on 12 and 13 points

This file is self-contained: it imports Mathlib only. It states two targets with `sorry`.
The proofs, under the same names and types, are in `VSI.Combinatorics.UnionFree`.

* `block_packing`: a general way to combine union-free families that live inside blocks.
* `initial_bounds`: union-free families of at least 1034 sets on 12 points and at least
  1958 sets on 13 points. These are lower bounds only.

A family is union-free in the strong sense used here: every member is nonempty, and no member
equals the union of any nonempty family of other members, of any size.
-/

@[expose] public section
namespace VSI.Combinatorics.UnionFree
open Finset

/-- A family of distinct subsets of an `n`-point set. -/
abbrev Family (n : ℕ) := Finset (Finset (Fin n))

/-- Members are nonempty and none is the union of a nonempty family of other members. -/
def UF {n : ℕ} (F : Family n) : Prop :=
  ∀ S ∈ F, S.Nonempty ∧ ∀ H : Family n, H.Nonempty → H ⊆ F → S ∉ H → H.biUnion id ≠ S

/-- The maximum size of a union-free family on `n` points is at least `b`. -/
def Lower (n b : ℕ) := ∃ F : Family n, UF F ∧ b ≤ F.card

variable {ι : Type} [Fintype ι]

/-- The `k`-sets contained in none of the blocks `X i`. -/
def outside {n : ℕ} (k : ℕ) (X : ι → Finset (Fin n)) : Family n :=
  (univ.powersetCard k).filter fun S => ∀ i, ¬ S ⊆ X i

/-- Union-free families inside blocks may be combined with all outside `k`-sets if members
from distinct blocks are incomparable and their union has size greater than `k`. -/
theorem block_packing {n k : ℕ} (hk : 1 ≤ k) (_hkn : k ≤ n)
    (X : ι → Finset (Fin n)) (B : ι → Family n)
    (inside : ∀ i, ∀ S ∈ B i, S ⊆ X i)
    (free : ∀ i, UF (B i))
    (cross : ∀ i j, i ≠ j → ∀ P ∈ B i, ∀ Q ∈ B j,
      k + 1 ≤ (P ∪ Q).card ∧ ¬ P ⊆ Q ∧ ¬ Q ⊆ P) :
    UF (outside k X ∪ univ.biUnion B) := by
  sorry

/-- On 12 and 13 points there exist union-free families of at least 1034
and 1958 nonempty sets respectively. Neither bound asserts optimality. -/
theorem initial_bounds : Lower 12 1034 ∧ Lower 13 1958 := by
  sorry

end VSI.Combinatorics.UnionFree
