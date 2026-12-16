# Improved bounds for five small extremal problems in the OEIS, with explicit witnesses

Devin Liu · Verified Superintelligence, Inc. · 2026-12-11 · Preprint v1

[doi:10.5281/zenodo.25098600](https://doi.org/10.5281/zenodo.25098600) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The [preprint](https://zenodo.org/records/25098600/files/note.pdf) improves bounds for five sequences listed on the OEIS on December 11, 2026. A dominating set gives an upper bound on the minimum size. The other constructions give lower bounds on maximum sizes.

| Sequence | Witness | Bound |
| --- | --- | --- |
| [A350547](https://oeis.org/A350547) | [Points in a triangular-lattice hexagon](../certificates/A350547/lower/a350547-n9-k61.txt) with no equilateral triangle | a(9) ≥ 61 |
| [A365621](https://oeis.org/A365621) | [Free nonominoes](../certificates/A365621/upper/a365621-n9-k47.txt) covering all 1,285 shapes within one cell move | a(9) ≤ 47 |
| [A398429](https://oeis.org/A398429) | [Sidon set of multinomial coefficients](../certificates/A398429/lower/a398429-n17-k96.txt) | a(17) ≥ 96 |
| [A309370](https://oeis.org/A309370) | Sidon sets of binary vectors in dimensions [10](../certificates/A309370/lower/a309370-n10-k67.txt) and [11](../certificates/A309370/lower/a309370-n11-k93.txt) | a(10) ≥ 67, a(11) ≥ 93 |
| [A400437](https://oeis.org/A400437) | [Points on the discrete torus](../certificates/A400437/lower/a400437-n40-k30.txt) with no three on a line | a(40) ≥ 30 |

A Sidon set has distinct sums for all unordered pairs, including repeated elements. Vector sums here use ordinary integer addition in each coordinate.

## Verification

Run `python3 verify.py` here with Python 3.8+ (standard library). Expect `ALL OK` after the three checkers finish. The wrapper now starts each checker in isolated mode so environment settings cannot disable assertions. The witnesses are unchanged from Zenodo. The checkers moved to `certificates/` with only their data paths adjusted, and the combined checker for A350547, A365621 and A398429 was split by sequence.

## Moved files

Witnesses and checkers now live under [`certificates/`](../certificates/), grouped by OEIS sequence. The scripts left here run them and print the same output as before.

| Former path | Current path |
| --- | --- |
| `a350547-n9-k61.txt` | [`certificates/A350547/lower/a350547-n9-k61.txt`](../certificates/A350547/lower/a350547-n9-k61.txt) |
| `verify_a350547_a365621_a398429.py` | [`certificates/A350547/verify.py`](../certificates/A350547/verify.py) |
| `a365621-n9-k47.txt` | [`certificates/A365621/upper/a365621-n9-k47.txt`](../certificates/A365621/upper/a365621-n9-k47.txt) |
| `verify_a350547_a365621_a398429.py` | [`certificates/A365621/verify.py`](../certificates/A365621/verify.py) |
| `a398429-n17-k96.txt` | [`certificates/A398429/lower/a398429-n17-k96.txt`](../certificates/A398429/lower/a398429-n17-k96.txt) |
| `verify_a350547_a365621_a398429.py` | [`certificates/A398429/verify.py`](../certificates/A398429/verify.py) |
| `a309370-n10-k67.txt` | [`certificates/A309370/lower/a309370-n10-k67.txt`](../certificates/A309370/lower/a309370-n10-k67.txt) |
| `a309370-n11-k93.txt` | [`certificates/A309370/lower/a309370-n11-k93.txt`](../certificates/A309370/lower/a309370-n11-k93.txt) |
| `verify_a309370.py` | [`certificates/A309370/verify.py`](../certificates/A309370/verify.py) |
| `a400437-n40-k30.txt` | [`certificates/A400437/lower/a400437-n40-k30.txt`](../certificates/A400437/lower/a400437-n40-k30.txt) |
| `verify_a400437.py` | [`certificates/A400437/verify.py`](../certificates/A400437/verify.py) |

## Use of AI tools

This research was conducted at Verified Superintelligence, Inc., under the direction of the author. AI agents assisted with problem selection, writing and running search and verification programs, literature searches, and drafting the note. The author takes full responsibility for the research and its conclusions.
