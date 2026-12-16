# Improved bounds for five small extremal problems in the OEIS, with explicit witnesses

- **Author:** Devin Liu, Verified Superintelligence, Inc.
- **Status:** Preprint, version 1, 11 December 2026. Not peer reviewed.
- **DOI:** [10.5281/zenodo.25098600](https://doi.org/10.5281/zenodo.25098600)
- **Licence:** [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Main results

| Sequence | Object | Listed on 11 December 2026 | New bound |
| --- | --- | --- | --- |
| [A350547](https://oeis.org/A350547) | Equilateral-triangle-free set in a hexagon | a(9) ≥ 60 | a(9) ≥ 61 |
| [A365621](https://oeis.org/A365621) | Dominating set of nonominoes | a(9) ≤ 53 | a(9) ≤ 47 |
| [A398429](https://oeis.org/A398429) | Sidon set of multinomial coefficients | a(17) ≥ 89 | a(17) ≥ 96 |
| [A309370](https://oeis.org/A309370) | Sidon set in {0,1}ⁿ | a(10) ≥ 66, a(11) ≥ 92 | a(10) ≥ 67, a(11) ≥ 93 |
| [A400437](https://oeis.org/A400437) | No three in line on a torus | a(40) ≥ 27 | a(40) ≥ 30 |

All bounds are one-sided. None is claimed to be optimal.

## Abstract

We give explicit witnesses improving the bounds listed in the On-Line Encyclopedia of Integer Sequences (OEIS) for five extremal problems: a 61-point subset of the side-9 hexagon of the triangular lattice with no equilateral triangle (A350547, listed bound 60); a dominating set of 47 nonominoes in the graph where two free polyominoes are adjacent if they differ by moving one cell (A365621, listed bound 53); a Sidon set of 96 distinct multinomial coefficients of order 17 (A398429, listed bound 89); Sidon subsets of {0,1}¹⁰ and {0,1}¹¹ with 67 and 93 elements (A309370, listed bounds 66 and 92); and a 30-point subset of Z₄₀ × Z₄₀ with no three points on a line (A400437, listed bound 27). All were found by simulated annealing and are verified by short exhaustive checks. None is shown to be optimal.

## Files

| File | Contents |
| --- | --- |
| [`manuscript.pdf`](manuscript.pdf) | The deposited `note.pdf`, byte for byte. |

## Certificates and Lean

- Certificates: [`A350547`](../../certificates/A350547/), [`A365621`](../../certificates/A365621/), [`A398429`](../../certificates/A398429/), [`A309370`](../../certificates/A309370/), [`A400437`](../../certificates/A400437/). The publication directory is [`five-bounds/`](../../five-bounds/).
- Lean: none.

## Use of AI tools

From the preprint: This research was conducted at Verified Superintelligence, Inc., under the direction of the author. AI agents assisted with problem selection, writing and running search and verification programs, literature searches, and drafting the note. The author takes full responsibility for the research and its conclusions.
