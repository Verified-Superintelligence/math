# The extremal determinants of Hessenberg–Toeplitz matrices at order 16

- **Author:** Devin Liu, Verified Superintelligence, Inc.
- **Status:** Preprint, version 1.2, 12 December 2026. Not peer reviewed.
- **DOI:** [10.5281/zenodo.25125745](https://doi.org/10.5281/zenodo.25125745)
- **Licence:** [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Main result

Consider 16 × 16 upper Hessenberg–Toeplitz matrices whose subdiagonal value and 16 first-row entries form a permutation of 1 through 17. Exact enumeration gives both determinant extrema, and both occur with subdiagonal 17.

| OEIS entry | Extremum | Determinant |
| --- | --- | ---: |
| [A403325](https://oeis.org/A403325)(16) | Maximum | 13,377,431,219,985,545,367,319 |
| [A403326](https://oeis.org/A403326)(16) | Minimum | −1,284,359,304,147,477,053,976 |

## Summary

The determinant is affine in the last eight first-row entries once the subdiagonal and the first eight are fixed, so each prefix has an exact optimal completion. Two independent exact-arithmetic implementations agreed on the extrema for each of the 17 subdiagonal values. The maximum confirms [Malcolm McBratney’s earlier result](https://doi.org/10.5281/zenodo.25084620). The preprint also conjectures a closed formula for A403325(n) for all n ≥ 11. That formula remains a conjecture here.

## Files

| File | Contents |
| --- | --- |
| [`manuscript.pdf`](manuscript.pdf) | The deposited version 1.2, byte for byte. Formerly `determinants-16/n16-determinants.pdf`. |

## Certificates and Lean

- Certificates: [`certificates/A403325/`](../../certificates/A403325/) and [`certificates/A403326/`](../../certificates/A403326/) check that the two values are attained. Extremality rests on the enumeration described in the preprint.
- Lean: none.

## Use of AI tools

From the preprint: This research was conducted at Verified Superintelligence, Inc., under the direction of Devin Liu. AI tools assisted with implementing the enumeration, finding the formula for the maximum, independently checking the computations, and drafting this note.
