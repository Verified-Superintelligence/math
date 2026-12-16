module
public import VSI.Combinatorics.UnionFree.BlockPacking

/-!
# Union-free families on 12 and 13 points

`initial_bounds` proves that there are union-free families of at least 1034 sets on 12 points
and at least 1958 sets on 13 points. Neither bound asserts optimality.

The 12-point family takes 22 six-sets that pairwise meet in at most 3 points, all five-subsets
of those blocks, and every other six-set: 132 + 902 = 1034. The 13-point family embeds it and
adds the 924 seven-sets that contain the new point.
-/

@[expose] public section
namespace VSI.Combinatorics.UnionFree
open Finset

/-- From 22 six-subsets of a 12-point set that pairwise meet in at most 3 points, block
packing with `k = 6` gives a union-free family of 1034 sets. -/
theorem fromBlocks (D : Family 12) (hd : D.card = 22)
    (hs : ∀ b ∈ D, b.card = 6)
    (hm : ∀ b ∈ D, ∀ c ∈ D, b ≠ c → (b ∩ c).card ≤ 3) : Lower 12 1034 := by
  let X : D → Finset (Fin 12) := fun b => b.val
  let B : D → Family 12 := fun b => (X b).powersetCard 5
  have low : ∀ b, ∀ P ∈ B b, P ⊆ X b ∧ P.card = 5 := fun _ _ hp => mem_powersetCard.mp hp
  have cross : ∀ i j, i ≠ j → ∀ P ∈ B i, ∀ Q ∈ B j,
      6 + 1 ≤ (P ∪ Q).card ∧ ¬ P ⊆ Q ∧ ¬ Q ⊆ P := by
    intro i j hij P hp Q hq
    obtain ⟨p,h⟩ := low i P hp
    obtain ⟨q,g⟩ := low j Q hq
    have t := (card_le_card (inter_subset_inter p q)).trans
      (hm i i.property j j.property (fun he => hij (Subtype.ext he)))
    have e := card_union_add_card_inter P Q
    refine ⟨by omega,fun l => ?_,fun l => ?_⟩
    · rw [union_eq_right.mpr l] at e
      omega
    · rw [union_eq_left.mpr l] at e
      omega
  have free : ∀ i, UF (B i) := by
    intro i P hp
    have h := (low i P hp).2
    refine ⟨card_pos.mp (by omega), ?_⟩
    rintro H ⟨Q,hq⟩ hsub hn he
    have sub : Q ⊆ P := by
      intro x hx
      rw [← he]
      exact mem_biUnion.mpr ⟨Q,hq,hx⟩
    exact hn ((eq_of_subset_of_card_le sub (by rw [h,(low i Q (hsub hq)).2])) ▸ hq)
  refine ⟨_,block_packing (k:=6) (by decide) (by decide) X B
    (fun i P hp => (low i P hp).1) free cross,?_⟩
  have out : outside 6 X = (univ.powersetCard 6) \ D := by
    ext S
    rw [outside,mem_filter,mem_sdiff]
    refine and_congr_right fun h => ⟨fun t hs' => t ⟨S,hs'⟩ (Subset.refl _),?_⟩
    intro t i hi
    have he : S = i.val := eq_of_subset_of_card_le hi (by rw [hs _ i.property,(mem_powersetCard.mp h).2])
    exact t (he.symm ▸ i.property)
  have pd : (↑(univ : Finset D) : Set D).PairwiseDisjoint B := by
    intro i _ j _ hij
    exact disjoint_left.mpr fun P hp hq => (cross i j hij P hp P hq).2.1 (Subset.refl _)
  have dis : Disjoint (outside 6 X) (univ.biUnion B) := by
    apply disjoint_left.mpr
    intro P hp h
    obtain ⟨i,_,hi⟩ := mem_biUnion.mp h
    have t := (mem_powersetCard.mp (mem_filter.mp hp).1).2
    have g := (low i P hi).2
    omega
  rw [card_union_of_disjoint dis,card_biUnion pd,out,card_sdiff_of_subset
    (show D ⊆ univ.powersetCard 6 from fun b hb => mem_powersetCard.mpr ⟨subset_univ _,hs b hb⟩),
    card_powersetCard,hd]
  have cb (i : D) : (B i).card = 6 := by
    change (i.val.powersetCard 5).card = 6
    rw [card_powersetCard,hs _ i.property]
    decide
  simp only [cb,sum_const,smul_eq_mul,card_univ,Fintype.card_fin,Fintype.card_coe,hd]
  decide

/-- Twenty-two six-subsets of a 12-point set. `blocks12_spec` checks the only properties the
proof uses: there are 22 of them, each has 6 points, and any two meet in at most 3 points. -/
def blocks12 : Finset (Finset (Fin 12)) := {
  {1, 3, 4, 5, 9, 11},
  {2, 4, 5, 6, 10, 11},
  {0, 3, 5, 6, 7, 11},
  {1, 4, 6, 7, 8, 11},
  {2, 5, 7, 8, 9, 11},
  {3, 6, 8, 9, 10, 11},
  {0, 4, 7, 9, 10, 11},
  {0, 1, 5, 8, 10, 11},
  {0, 1, 2, 6, 9, 11},
  {1, 2, 3, 7, 10, 11},
  {0, 2, 3, 4, 8, 11},
  {0, 2, 6, 7, 8, 10},
  {0, 1, 3, 7, 8, 9},
  {1, 2, 4, 8, 9, 10},
  {0, 2, 3, 5, 9, 10},
  {0, 1, 3, 4, 6, 10},
  {0, 1, 2, 4, 5, 7},
  {1, 2, 3, 5, 6, 8},
  {2, 3, 4, 6, 7, 9},
  {3, 4, 5, 7, 8, 10},
  {0, 4, 5, 6, 8, 9},
  {1, 5, 6, 7, 9, 10}}

set_option maxRecDepth 8000 in
set_option maxHeartbeats 3000000 in
/-- The block system has 22 blocks of size 6 that pairwise meet in at most 3 points. -/
theorem blocks12_spec : blocks12.card = 22 ∧ (∀ b ∈ blocks12, b.card = 6) ∧
    ∀ b ∈ blocks12, ∀ c ∈ blocks12, b ≠ c → (b ∩ c).card ≤ 3 := by
  decide +kernel

/-- There is a union-free family of at least 1034 sets on 12 points. -/
theorem twelve : Lower 12 1034 :=
  fromBlocks blocks12 blocks12_spec.1 blocks12_spec.2.1 blocks12_spec.2.2

/-- A union-free family of at least 1034 sets on 12 points extends to one of at least 1958
sets on 13 points by adding the 924 seven-sets through the new point. -/
theorem extend13 (h : Lower 12 1034) : Lower 13 1958 := by
  obtain ⟨F,hF,hc⟩ := h
  let e : Fin 12 ↪ Fin 13 := Fin.castSuccEmb
  let z : Fin 13 := Fin.last 12
  let A := F.image (fun P => P.map e)
  let L := (univ.erase z).powersetCard 6
  let B := L.image (insert z)
  have avoid : ∀ x ∈ A, z ∉ x := by
    intro x hx
    obtain ⟨p,_,rfl⟩ := mem_image.mp hx
    simp only [z,e,mem_map]; rintro ⟨i,_,hi⟩; exact Fin.castSucc_ne_last i hi
  have large : ∀ x ∈ B, z ∈ x ∧ x.card = 7 := by
    intro x hx
    obtain ⟨p,hp,rfl⟩ := mem_image.mp hx
    obtain ⟨s,c⟩ := mem_powersetCard.mp hp
    exact ⟨mem_insert_self .., by rw [card_insert_of_notMem (fun h => notMem_erase _ _ (s h)),c]⟩
  refine ⟨A ∪ B,?_,?_⟩
  · intro x hx
    rcases mem_union.mp hx with ha|hb
    · obtain ⟨p,hp,rfl⟩ := mem_image.mp ha
      refine ⟨(hF p hp).1.map,?_⟩
      intro H hH hs hn he
      have src : ∀ t ∈ H, ∃ q ∈ F, q.map e = t := by
        intro t ht
        rcases mem_union.mp (hs ht) with ht'|ht'
        · exact mem_image.mp ht'
        · apply (avoid _ ha).elim
          rw [← he]
          exact mem_biUnion.mpr ⟨t,ht,(large t ht').1⟩
      let G := F.filter (fun q => q.map e ∈ H)
      obtain ⟨t,ht⟩ := hH
      obtain ⟨q,hq,rfl⟩ := src t ht
      refine (hF p hp).2 G ⟨q,mem_filter.mpr ⟨hq,ht⟩⟩ (filter_subset _ _) (fun h => hn (mem_filter.mp h).2) ?_
      ext i
      constructor
      · intro hi
        obtain ⟨r,hr,hir⟩ := mem_biUnion.mp hi
        have hh : e i ∈ p.map e := he ▸ (show e i ∈ H.biUnion id from
          mem_biUnion.mpr ⟨r.map e,(mem_filter.mp hr).2,mem_map.mpr ⟨i,hir,rfl⟩⟩)
        simpa using hh
      · intro hi
        have hh : e i ∈ H.biUnion id := by rw [he]; exact mem_map.mpr ⟨i,hi,rfl⟩
        obtain ⟨r,hr,hir⟩ := mem_biUnion.mp hh
        obtain ⟨s,hs',rfl⟩ := src r hr
        exact mem_biUnion.mpr ⟨s,mem_filter.mpr ⟨hs',hr⟩,by simpa using hir⟩
    · refine ⟨⟨z,(large x hb).1⟩,?_⟩
      intro H _ hs hn he
      have hz := (large x hb).1
      rw [← he] at hz
      obtain ⟨t,ht,hzt⟩ := mem_biUnion.mp hz
      rcases mem_union.mp (hs ht) with h|h
      · exact avoid t h hzt
      have sub : t ⊆ x := by
        intro i hi
        rw [← he]
        exact mem_biUnion.mpr ⟨t,ht,hi⟩
      exact hn (eq_of_subset_of_card_le sub (by rw [(large x hb).2,(large t h).2]) ▸ ht)
  · have dis : Disjoint A B := disjoint_left.mpr fun x ha hb => avoid x ha (large x hb).1
    have ca : A.card = F.card := card_image_of_injective _ (map_injective e)
    have cb : B.card = L.card := by
      apply card_image_iff.mpr
      intro p hp q hq he
      have h1 : z ∉ p := fun h => notMem_erase _ _ ((mem_powersetCard.mp hp).1 h)
      have h2 : z ∉ q := fun h => notMem_erase _ _ ((mem_powersetCard.mp hq).1 h)
      simpa [h1,h2] using congrArg (fun s : Finset (Fin 13) => s.erase z) he
    have cl : L.card = 924 := by
      unfold L
      rw [card_powersetCard,card_erase_of_mem (mem_univ _),card_univ,Fintype.card_fin]
      decide
    rw [card_union_of_disjoint dis,ca,cb,cl]
    omega

/-- On 12 and 13 points there exist union-free families of at least 1034
and 1958 nonempty sets respectively. Neither bound asserts optimality. -/
theorem initial_bounds : Lower 12 1034 ∧ Lower 13 1958 :=
  ⟨twelve, extend13 twelve⟩

end VSI.Combinatorics.UnionFree
