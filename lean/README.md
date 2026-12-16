# Lean formalizations

Lean 4 proofs of released results, built against a pinned Lean toolchain and Mathlib.

| Path | Contents |
| --- | --- |
| `VSI/` | The library. Proofs are grouped by area. |
| `Challenges/` | Self-contained statements. Each imports Mathlib only and leaves its targets as `sorry`. |
| `submissions/` | Registration metadata, one directory per submission. |
| `Axioms.lean` | Prints the axioms each main theorem depends on. |

## Union-free families

A family of nonempty subsets of an n-point set is union-free when no member is the union of a nonempty family of other members.

| Theorem | Statement | Module |
| --- | --- | --- |
| `block_packing` | Union-free families inside blocks combine with all k-sets outside the blocks, if members from distinct blocks are incomparable and their union has more than k points. | `VSI.Combinatorics.UnionFree.BlockPacking` |
| `initial_bounds` | There are union-free families of at least 1034 sets on 12 points and at least 1958 sets on 13 points. | `VSI.Combinatorics.UnionFree.Bounds` |

Both are lower bounds. Neither asserts optimality. The statements are in [`Challenges/UnionFree.lean`](Challenges/UnionFree.lean) and the names are in the namespace `VSI.Combinatorics.UnionFree`.

## Building

Lean `v4.36.0` and Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, pinned in `lean-toolchain`, `lakefile.toml` and `lake-manifest.json`.

```sh
lake exe cache get
lake build
lake env lean Axioms.lean
```

The build reports two `sorry` warnings, both in `Challenges/UnionFree.lean`, where they are intended. The last command should list only `propext`, `Classical.choice` and `Quot.sound` for every theorem.
