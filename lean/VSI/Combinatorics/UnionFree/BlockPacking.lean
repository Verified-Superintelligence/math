module
public import VSI.Combinatorics.UnionFree.Basic

/-!
# The block packing theorem

Union-free families that live inside blocks can be combined with every `k`-set lying in no
block, provided members from distinct blocks are incomparable and their union has more than
`k` points.
-/

@[expose] public section
namespace VSI.Combinatorics.UnionFree
open Finset

variable {ι : Type} [Fintype ι]

/-- Union-free families inside blocks may be combined with all outside `k`-sets if members
from distinct blocks are incomparable and their union has size greater than `k`. -/
theorem block_packing {n k : ℕ} (hk : 1 ≤ k) (_hkn : k ≤ n)
    (X : ι → Finset (Fin n)) (B : ι → Family n)
    (inside : ∀ i, ∀ S ∈ B i, S ⊆ X i)
    (free : ∀ i, UF (B i))
    (cross : ∀ i j, i ≠ j → ∀ P ∈ B i, ∀ Q ∈ B j,
      k + 1 ≤ (P ∪ Q).card ∧ ¬ P ⊆ Q ∧ ¬ Q ⊆ P) :
    UF (outside k X ∪ univ.biUnion B) := by
  have out : ∀ S ∈ outside k X, S.card = k ∧ ∀ i, ¬ S ⊆ X i := by
    intro S h
    obtain ⟨h₁,h₂⟩ := mem_filter.mp h
    exact ⟨(mem_powersetCard.mp h₁).2,h₂⟩
  intro S hS
  have under : ∀ H : Family n, H.biUnion id = S → ∀ T ∈ H, T ⊆ S := by
    intro H he T hT x hx
    rw [← he]
    exact mem_biUnion.mpr ⟨T,hT,hx⟩
  rcases mem_union.mp hS with hK|hB
  · obtain ⟨hs, hn⟩ := out S hK
    refine ⟨card_pos.mp (hs.symm ▸ hk), ?_⟩
    intro H hh hsub hnot he
    have small := under H he
    have src : ∀ T ∈ H, ∃ i, T ∈ B i := by
      intro T ht
      rcases mem_union.mp (hsub ht) with ht'|ht'
      · have eq := eq_of_subset_of_card_le (small T ht) (by rw [hs,(out T ht').1])
        exact (hnot (eq ▸ ht)).elim
      · obtain ⟨i,_,hi⟩ := mem_biUnion.mp ht'
        exact ⟨i,hi⟩
    obtain ⟨P,hp⟩ := hh
    obtain ⟨i,hi⟩ := src P hp
    apply hn i
    intro x hx
    rw [← he] at hx
    obtain ⟨Q,hq,hx⟩ := mem_biUnion.mp hx
    obtain ⟨j,hj⟩ := src Q hq
    by_cases hij : i = j
    · subst j
      exact inside i Q hj hx
    · have hle := card_le_card (union_subset (small P hp) (small Q hq))
      have hgt := (cross i j hij P hi Q hj).1
      omega
  · obtain ⟨i,_,hi⟩ := mem_biUnion.mp hB
    refine ⟨(free i S hi).1, ?_⟩
    intro H hh hsub hnot he
    refine (free i S hi).2 H hh ?_ hnot he
    intro T ht
    have incl := under H he T ht
    rcases mem_union.mp (hsub ht) with ht'|ht'
    · exact ((out T ht').2 i (incl.trans (inside i S hi))).elim
    · obtain ⟨j,_,hj⟩ := mem_biUnion.mp ht'
      by_cases h : j = i
      · exact h ▸ hj
      · exact ((cross j i h T hj S hi).2.1 incl).elim

end VSI.Combinatorics.UnionFree
