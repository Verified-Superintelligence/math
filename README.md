# Verified Superintelligence · Mathematics

Mathematical results by Devin Liu at Verified Superintelligence. Each publication links to a versioned Zenodo record with the evidence needed to check its claims.

## Exact results

### [The extremal determinants of Hessenberg–Toeplitz matrices at order 16](https://doi.org/10.5281/zenodo.25125745)

Preprint · December 12, 2026 · Version 1.2

Consider 16 × 16 upper Hessenberg–Toeplitz matrices whose subdiagonal value and 16 first-row entries form a permutation of 1 through 17. Both determinant extrema occur with subdiagonal 17.

| Extremum | Determinant |
| --- | ---: |
| Maximum | 13,377,431,219,985,545,367,319 |
| Minimum | −1,284,359,304,147,477,053,976 |

Two independent implementations agreed on both extrema for each of the 17 possible subdiagonal values. The maximum confirms [Malcolm McBratney’s earlier result](https://doi.org/10.5281/zenodo.25084620). The proposed formula for [A403325](https://oeis.org/A403325) for all n ≥ 11 remains a conjecture.

## Bounds and certificates

The tables use the notation of the [On-Line Encyclopedia of Integer Sequences](https://oeis.org/) (OEIS). Each sequence link gives the problem definition. A witness establishes the stated bound and leaves open whether it is optimal.

### [New bounds for six OEIS sequences, with checkable witnesses](https://doi.org/10.5281/zenodo.25162849)

Dataset · December 13, 2026 · Version 1.0

A witness for **A296994** rules out the previously listed value of 98. A separate fractional-cover certificate narrows the possible values to 100 or 101, assuming the OEIS value a(16) = 61. The lower bound of 100 holds independently of that assumption.

| Sequence | Published bound |
| --- | --- |
| [A296994](https://oeis.org/A296994) | 100 ≤ a(21) ≤ 101 |
| [A228882](https://oeis.org/A228882) | a(10) ≥ 271 |
| [A226220](https://oeis.org/A226220) | a(11) ≥ 149 at p = 31 |
| [A399997](https://oeis.org/A399997) | a(18) ≥ 131, a(19) ≥ 145, a(21) ≥ 178 |
| [A255981](https://oeis.org/A255981) | a(8) ≥ 30 |
| [A271449](https://oeis.org/A271449) | a(8) ≥ 23 |

To check the certificates, extract the dataset and run `sh verify.sh` from the extracted directory. The checkers use only the Python 3 standard library.

### [Improved bounds for five small extremal problems in the OEIS, with explicit witnesses](https://doi.org/10.5281/zenodo.25098600)

Preprint · December 11, 2026 · Version 1

The archive includes six witnesses and Python verification scripts.

| Sequence | Published bound |
| --- | --- |
| [A350547](https://oeis.org/A350547) | a(9) ≥ 61 |
| [A365621](https://oeis.org/A365621) | a(9) ≤ 47 |
| [A398429](https://oeis.org/A398429) | a(17) ≥ 96 |
| [A309370](https://oeis.org/A309370) | a(10) ≥ 67, a(11) ≥ 93 |
| [A400437](https://oeis.org/A400437) | a(40) ≥ 30 |

### [A 39-point subset of the 15 × 15 grid with no isosceles right triangle](https://doi.org/10.5281/zenodo.25073611)

Preprint · December 10, 2026 · Version 1

No three of the 39 points form an isosceles right triangle in any orientation. This raises the lower bound for [A271906](https://oeis.org/A271906) at n = 15 from 38 to **39**.

[Explore the construction](https://verifiedsi.co/research/right-isosceles/) or check it directly. For each ordered pair of distinct points, rotate the second point 90° counterclockwise about the first and confirm that the result lies outside the set. The 39 × 38 = 1,482 checks cover every possible triangle.

## Citation

Please cite the DOI of the specific preprint or dataset linked above. Each Zenodo record provides the citation and license for that release.
