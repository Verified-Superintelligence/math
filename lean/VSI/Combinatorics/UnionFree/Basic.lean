module
public import Mathlib

/-!
# Union-free families: definitions

A family of nonempty subsets of an `n`-point set is union-free when no member is the union
of a nonempty family of other members. This file fixes the definitions used by the block
packing theorem and by the lower bounds on 12 and 13 points.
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

end VSI.Combinatorics.UnionFree
