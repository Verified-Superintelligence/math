# A 39-point subset of the 15 × 15 grid with no isosceles right triangle

Devin Liu · Verified Superintelligence, Inc. · 2026-12-10 · Preprint v1

[doi:10.5281/zenodo.25073611](https://doi.org/10.5281/zenodo.25073611) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

No three of the 39 points form an isosceles right triangle in any orientation. This raises the lower bound for [A271906](https://oeis.org/A271906) at n = 15 from 38 to **39**.

[Explore the construction](https://verifiedsi.co/research/right-isosceles/) or check it directly. For each ordered pair of distinct points, rotate the second point 90° counterclockwise about the first and confirm that the result lies outside the set. The 39 × 38 = 1,482 checks cover every possible triangle.

## Verification

Run `python3 verify.py` here with Python 3.8+ (standard library). The added checker reads the [39 points](../certificates/A271906/lower/a271906-n15-k39.txt), checks distinctness and grid membership, and tests all ordered pairs. Each triangle has a right-angle vertex and an ordering of its two legs related by this rotation.

The coordinate file is unchanged from the [Zenodo preprint](https://zenodo.org/records/25073611/files/a271906-note.pdf). The first two lines give the side length and point count. Coordinates start at zero.

## Moved files

Witnesses and checkers now live under [`certificates/`](../certificates/), grouped by OEIS sequence. The scripts left here run them and print the same output as before.

| Former path | Current path |
| --- | --- |
| `a271906-n15-k39.txt` | [`certificates/A271906/lower/a271906-n15-k39.txt`](../certificates/A271906/lower/a271906-n15-k39.txt) |
| `verify.py` | [`certificates/A271906/verify.py`](../certificates/A271906/verify.py) |

## Use of AI tools

The author directed this research at Verified Superintelligence, Inc. AI agents assisted with problem selection, search and verification code and runs, literature searches, and drafting. The author takes full responsibility for the results.
