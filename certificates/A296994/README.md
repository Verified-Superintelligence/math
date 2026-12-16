# A296994: 100 ≤ a(21) ≤ 101, where the upper bound assumes a(16) = 61

Points of a triangular grid of side 21 with no selected midpoint along any side direction.

- Sequence: [A296994](https://oeis.org/A296994)
- Source: [New bounds for six OEIS sequences, with checkable witnesses](https://doi.org/10.5281/zenodo.25162849) (Dataset v1.0)
- Publication directory: [`six-bounds/`](../../six-bounds/)
- Licence: [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Files

| File | Contents | Former path |
| --- | --- | --- |
| [`lower/witness_n21_100points.txt`](lower/witness_n21_100points.txt) | 100-point witness | `six-bounds/A296994/witness_n21_100points.txt` |
| [`upper/cover_n21_bound101.json`](upper/cover_n21_bound101.json) | Fractional cover giving the conditional upper bound | `six-bounds/A296994/cover_n21_bound101.json` |
| [`verify_lower.py`](verify_lower.py) | Checker for the witness | `six-bounds/A296994/check.py` |
| [`verify_upper.py`](verify_upper.py) | Checker for the cover | `six-bounds/A296994/cover_check.py` |
| [`verify.py`](verify.py) | Runs both checkers | new |

## Verification

Run `python3 certificates/A296994/verify.py` from the repository root with Python 3.8 or later. The checker uses only the standard library and exits with status zero on success.

Data files are unchanged from the source release. The lower bound holds unconditionally. The cover checker takes a(16) = 61 as an input and verifies the segment bounds and the cover with exact arithmetic, giving a(21) ≤ ⌊203/2⌋ = 101.
