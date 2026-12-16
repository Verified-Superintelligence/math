# Union-free families on 12 and 13 points: block packing and two lower bounds

- **Author:** Devin Liu, Verified Superintelligence, Inc.
- **Status:** Preprint, version 1, December 2026. Not peer reviewed.
- **DOI:** [10.5281/zenodo.25262582](https://doi.org/10.5281/zenodo.25262582)
- **Licence:** [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Main results

A family of nonempty subsets of an n-point set is union-free if no member is the union of other members. a(n) is the largest size of such a family ([A347025](https://oeis.org/A347025)).

| Result | Statement |
| --- | --- |
| Block packing theorem | Union-free families inside blocks combine with every k-set contained in no block, if members from distinct blocks are incomparable and their union has more than k points. |
| Lower bounds | a(12) ≥ 1034 and a(13) ≥ 1958 |

Both bounds are one-sided. Neither is claimed to be optimal.

## Abstract

A family of nonempty subsets of an n-point set is union-free if no member is the union of other members. Let a(n) be the largest size of such a family (OEIS A347025). We prove a block packing theorem: union-free families that live inside blocks can be combined with every k-set contained in no block, provided members from distinct blocks are incomparable and their union has more than k points. Applied to 22 six-subsets of a 12-point set that pairwise meet in at most 3 points, it gives a(12) ≥ 1034, and adding the seven-sets through a new point gives a(13) ≥ 1958. Both statements are lower bounds; no upper bound and no optimality is claimed. The theorem and both bounds are formalized in Lean 4 with Mathlib.

## Files

| File | Contents |
| --- | --- |
| [`manuscript.pdf`](manuscript.pdf) | The deposited `note.pdf`, byte for byte. |

## Certificates and Lean

- Certificates: none. The families are constructed in the Lean proof.
- Lean: [`lean/`](../../lean/), theorems `block_packing` and `initial_bounds` in `VSI.Combinatorics.UnionFree`. The statements are in [`lean/Challenges/UnionFree.lean`](../../lean/Challenges/UnionFree.lean).

## Use of AI tools

From the preprint: This research was conducted at Verified Superintelligence, Inc., under the direction of the author, who is responsible for the content. AI agents (Anthropic Claude models and OpenAI Codex) found the construction, developed the proofs, wrote the Lean formalization, compared the formal statements with the statements in this note, searched the literature and drafted this note. No AI system is an author. The author has not yet completed a full reading of every proof step; the Lean kernel checks the formal proofs.
