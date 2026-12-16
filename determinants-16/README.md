# The extremal determinants of Hessenberg–Toeplitz matrices at order 16

Devin Liu · Verified Superintelligence, Inc. · 2026-12-12 · Preprint v1.2

[doi:10.5281/zenodo.25125745](https://doi.org/10.5281/zenodo.25125745) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Consider 16 × 16 upper Hessenberg–Toeplitz matrices whose subdiagonal value and 16 first-row entries form a permutation of 1 through 17. Both determinant extrema occur with subdiagonal 17.

| Extremum | Determinant |
| --- | ---: |
| Maximum | 13,377,431,219,985,545,367,319 |
| Minimum | −1,284,359,304,147,477,053,976 |

Two independent implementations agreed on both extrema for each of the 17 possible subdiagonal values. The maximum confirms [Malcolm McBratney’s earlier result](https://doi.org/10.5281/zenodo.25084620). The proposed formula for [A403325](https://oeis.org/A403325) for all n ≥ 11 remains a conjecture.

## Checking the attaining matrices

Run `python3 verify.py` here with Python 3.8+ (standard library). It runs the checkers in [`certificates/A403325/`](../certificates/A403325/) and [`certificates/A403326/`](../certificates/A403326/), which contain the two first rows from the [unchanged preprint](../preprints/hessenberg-toeplitz/manuscript.pdf). They check the permutations and compute both signed determinants with exact integers.

For subdiagonal $b$ and first row $(t_0,\ldots,t_{15})$, expansion along the first row gives the leading determinants

$$D_0=1,\qquad D_m=\sum_{k=1}^m(-b)^{k-1}t_{k-1}D_{m-k}.$$

The two outputs should match the table. This added checker establishes attainment. The claim that all determinants lie between these values, inclusive, rests on the enumeration described in the paper. See [A403325](https://oeis.org/A403325) and [A403326](https://oeis.org/A403326) for the maximum and minimum sequences.

## Moved files

The preprint now lives under [`preprints/`](../preprints/hessenberg-toeplitz/). Witnesses and checkers now live under [`certificates/`](../certificates/), grouped by OEIS sequence. The scripts left here run them and print the same output as before.

| Former path | Current path |
| --- | --- |
| `verify.py` | [`certificates/A403325/verify.py`](../certificates/A403325/verify.py) |
| `verify.py` | [`certificates/A403326/verify.py`](../certificates/A403326/verify.py) |
| `n16-determinants.pdf` | [`preprints/hessenberg-toeplitz/manuscript.pdf`](../preprints/hessenberg-toeplitz/manuscript.pdf) |
