# A399997: a(18) ≥ 131, a(19) ≥ 145, a(21) ≥ 178

Sets of n integers from 0 through n(n−1)/2 with many distinct positive differences.

- Sequence: [A399997](https://oeis.org/A399997)
- Source: [New bounds for six OEIS sequences, with checkable witnesses](https://doi.org/10.5281/zenodo.25162849) (Dataset v1.0)
- Publication directory: [`six-bounds/`](../../six-bounds/)
- Licence: [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Files

| File | Contents | Former path |
| --- | --- | --- |
| [`lower/witness_n18_131.txt`](lower/witness_n18_131.txt) | Witness for n = 18 | `six-bounds/A399997/witness_n18_131.txt` |
| [`lower/witness_n19_145.txt`](lower/witness_n19_145.txt) | Witness for n = 19 | `six-bounds/A399997/witness_n19_145.txt` |
| [`lower/witness_n21_178.txt`](lower/witness_n21_178.txt) | Witness for n = 21 | `six-bounds/A399997/witness_n21_178.txt` |
| [`verify.py`](verify.py) | Checker | `six-bounds/A399997/check.py` |

## Verification

Run `python3 certificates/A399997/verify.py` from the repository root with Python 3.8 or later. The checker uses only the standard library and exits with status zero on success.

Data files are unchanged from the source release. The deposited header of the n = 21 file says 177. The 21 integers yield 178 distinct positive differences, and the checker confirms 178.
