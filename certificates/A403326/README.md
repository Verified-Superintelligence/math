# A403326: The order-16 minimum −1,284,359,304,147,477,053,976 is attained

Minimum determinant of an n × n upper Hessenberg–Toeplitz matrix whose subdiagonal value and first-row entries form a permutation of 1 through n + 1.

- Sequence: [A403326](https://oeis.org/A403326)
- Source: [The extremal determinants of Hessenberg–Toeplitz matrices at order 16](https://doi.org/10.5281/zenodo.25125745) (Preprint v1.2)
- Publication directory: [`determinants-16/`](../../determinants-16/)
- Licence: [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Files

| File | Contents | Former path |
| --- | --- | --- |
| [`verify.py`](verify.py) | Checker with the attaining first row embedded | `determinants-16/verify.py` |

## Verification

Run `python3 certificates/A403326/verify.py` from the repository root with Python 3.8 or later. The checker uses only the standard library and exits with status zero on success.

The checker establishes attainment only. That no smaller determinant occurs rests on the enumeration described in the preprint.
