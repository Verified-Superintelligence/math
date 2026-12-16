# A403325: The order-16 maximum 13,377,431,219,985,545,367,319 is attained

Maximum determinant of an n × n upper Hessenberg–Toeplitz matrix whose subdiagonal value and first-row entries form a permutation of 1 through n + 1.

- Sequence: [A403325](https://oeis.org/A403325)
- Source: [The extremal determinants of Hessenberg–Toeplitz matrices at order 16](https://doi.org/10.5281/zenodo.25125745) (Preprint v1.2)
- Publication directory: [`determinants-16/`](../../determinants-16/)
- Licence: [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Files

| File | Contents | Former path |
| --- | --- | --- |
| [`verify.py`](verify.py) | Checker with the attaining first row embedded | `determinants-16/verify.py` |

## Verification

Run `python3 certificates/A403325/verify.py` from the repository root with Python 3.8 or later. The checker uses only the standard library and exits with status zero on success.

The checker establishes attainment only. That no larger determinant occurs rests on the enumeration described in the preprint.
