# New bounds for six OEIS sequences, with checkable witnesses

Devin Liu · Verified Superintelligence, Inc. · 2026-12-13 · Dataset v1.0

[doi:10.5281/zenodo.25162849](https://doi.org/10.5281/zenodo.25162849) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The 100-point construction rules out the value 98 listed for A296994(21) on December 13, 2026. On December 27, 2026, [OEIS approved the removal of 98](https://oeis.org/history?seq=A296994). The entry now lists both bounds in the comments. Only the upper bound depends on a prior term. None of the eight witnesses establishes optimality.

| Sequence | Construction | Witnessed lower bound |
| --- | --- | --- |
| [A296994](https://oeis.org/A296994) | [Triangular grid](../certificates/A296994/) without a selected midpoint along any side direction | a(21) ≥ 100 |
| [A228882](https://oeis.org/A228882) | [Matrix](../certificates/A228882/) in which every entry has all smaller positive integers among its orthogonal neighbors | a(10) ≥ 271 by entry sum |
| [A226220](https://oeis.org/A226220) | [Functions modulo 31](../certificates/A226220/) satisfying ij ≡ f(i) + g(j) for 149 ordered pairs | a(11) ≥ 149 |
| [A399997](https://oeis.org/A399997) | [Sets of n integers](../certificates/A399997/) from 0 through n(n−1)/2 with many distinct positive differences | a(18) ≥ 131, a(19) ≥ 145, a(21) ≥ 178 |
| [A255981](https://oeis.org/A255981) | [Simple polygon](../certificates/A255981/) on an 8 × 8 grid without parallel edges | a(8) ≥ 30 |
| [A271449](https://oeis.org/A271449) | [Simple polygon](../certificates/A271449/) on the same grid without parallel or perpendicular edges | a(8) ≥ 23 |

## Why the conditional upper bound is 101

The [fractional cover](../certificates/A296994/upper/cover_n21_bound101.json) assigns nonnegative weights to line segments and two triangles of side 16. Every grid point receives total weight at least one. Counting selected points with these weights can only increase their total. On a segment, the selected points must avoid three-term arithmetic progressions. On each triangle, **assume A296994(16) = 61**. Summing the weighted upper bounds gives 203/2. Rounding down gives a(21) ≤ 101.

The checker verifies the segment bounds and the cover with exact arithmetic. It takes 61 as an input. The 100-point witness holds independently.

## Verification

Run `sh verify.sh` here with a POSIX shell and Python 3.8+ (standard library). Exit status zero means all eight witnesses and the conditional certificate passed. For A399997 at n = 21 the deposited header says 177. The 21 integers actually yield 178 distinct positive differences.

The data files are unchanged. This summary adapts the deposited note and the scripts retain the claim checks without the small-instance search tests. See the [original dataset](https://doi.org/10.5281/zenodo.25162849) for comparisons with earlier bounds, including Pegg’s list and the indexing ambiguity for A226220.

## Moved files

Witnesses and checkers now live under [`certificates/`](../certificates/), grouped by OEIS sequence. The scripts left here run them and print the same output as before.

| Former path | Current path |
| --- | --- |
| `A296994/witness_n21_100points.txt` | [`certificates/A296994/lower/witness_n21_100points.txt`](../certificates/A296994/lower/witness_n21_100points.txt) |
| `A296994/cover_n21_bound101.json` | [`certificates/A296994/upper/cover_n21_bound101.json`](../certificates/A296994/upper/cover_n21_bound101.json) |
| `A296994/check.py` | [`certificates/A296994/verify_lower.py`](../certificates/A296994/verify_lower.py) |
| `A296994/cover_check.py` | [`certificates/A296994/verify_upper.py`](../certificates/A296994/verify_upper.py) |
| `A228882/witness_n10_271.txt` | [`certificates/A228882/lower/witness_n10_271.txt`](../certificates/A228882/lower/witness_n10_271.txt) |
| `A228882/check.py` | [`certificates/A228882/verify.py`](../certificates/A228882/verify.py) |
| `A226220/witness_n11_p31_149.txt` | [`certificates/A226220/lower/witness_n11_p31_149.txt`](../certificates/A226220/lower/witness_n11_p31_149.txt) |
| `A226220/check.py` | [`certificates/A226220/verify.py`](../certificates/A226220/verify.py) |
| `A399997/witness_n18_131.txt` | [`certificates/A399997/lower/witness_n18_131.txt`](../certificates/A399997/lower/witness_n18_131.txt) |
| `A399997/witness_n19_145.txt` | [`certificates/A399997/lower/witness_n19_145.txt`](../certificates/A399997/lower/witness_n19_145.txt) |
| `A399997/witness_n21_178.txt` | [`certificates/A399997/lower/witness_n21_178.txt`](../certificates/A399997/lower/witness_n21_178.txt) |
| `A399997/check.py` | [`certificates/A399997/verify.py`](../certificates/A399997/verify.py) |
| `A255981/witness_n8_30.txt` | [`certificates/A255981/lower/witness_n8_30.txt`](../certificates/A255981/lower/witness_n8_30.txt) |
| `A255981/check.py` | [`certificates/A255981/verify.py`](../certificates/A255981/verify.py) |
| `A271449/witness_n8_23.txt` | [`certificates/A271449/lower/witness_n8_23.txt`](../certificates/A271449/lower/witness_n8_23.txt) |
| `A271449/check.py` | [`certificates/A271449/verify.py`](../certificates/A271449/verify.py) |

## Use of AI tools

This research was conducted at Verified Superintelligence, Inc., under the direction of the author. AI agents assisted with problem selection, writing and running search and verification programs, literature searches, and drafting the note. The author takes full responsibility for the research and its conclusions.
