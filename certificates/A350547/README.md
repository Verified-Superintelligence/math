# A350547: a(9) ≥ 61

Points in a triangular-lattice hexagon of side 9 with no equilateral triangle.

- Sequence: [A350547](https://oeis.org/A350547)
- Source: [Improved bounds for five small extremal problems in the OEIS, with explicit witnesses](https://doi.org/10.5281/zenodo.25098600) (Preprint v1)
- Publication directory: [`five-bounds/`](../../five-bounds/)
- Licence: [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Files

| File | Contents | Former path |
| --- | --- | --- |
| [`lower/a350547-n9-k61.txt`](lower/a350547-n9-k61.txt) | 61-point witness | `five-bounds/a350547-n9-k61.txt` |
| [`verify.py`](verify.py) | Checker | `five-bounds/verify_a350547_a365621_a398429.py` |

## Verification

Run `python3 certificates/A350547/verify.py` from the repository root with Python 3.8 or later. The checker uses only the standard library and exits with status zero on success.

Data files are unchanged from the source release. The checker is the part for this sequence of the combined script `verify_a350547_a365621_a398429.py` in the Zenodo record, split out without other changes to the checks.
