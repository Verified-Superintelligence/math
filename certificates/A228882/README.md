# A228882: a(10) ≥ 271

A 10 × 10 matrix in which every entry has all smaller positive integers among its orthogonal neighbors. The bound is the entry sum.

- Sequence: [A228882](https://oeis.org/A228882)
- Source: [New bounds for six OEIS sequences, with checkable witnesses](https://doi.org/10.5281/zenodo.25162849) (Dataset v1.0)
- Publication directory: [`six-bounds/`](../../six-bounds/)
- Licence: [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Files

| File | Contents | Former path |
| --- | --- | --- |
| [`lower/witness_n10_271.txt`](lower/witness_n10_271.txt) | Matrix witness | `six-bounds/A228882/witness_n10_271.txt` |
| [`verify.py`](verify.py) | Checker | `six-bounds/A228882/check.py` |

## Verification

Run `python3 certificates/A228882/verify.py` from the repository root with Python 3.8 or later. The checker uses only the standard library and exits with status zero on success.

Data files are unchanged from the source release.
