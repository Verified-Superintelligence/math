# A365621: a(9) ≤ 47

47 free nonominoes covering all 1,285 shapes within one cell move. A dominating set gives an upper bound on the minimum size.

- Sequence: [A365621](https://oeis.org/A365621)
- Source: [Improved bounds for five small extremal problems in the OEIS, with explicit witnesses](https://doi.org/10.5281/zenodo.25098600) (Preprint v1)
- Publication directory: [`five-bounds/`](../../five-bounds/)
- Licence: [CC BY 4.0](../../LICENSES/CC-BY-4.0.md)

## Files

| File | Contents | Former path |
| --- | --- | --- |
| [`upper/a365621-n9-k47.txt`](upper/a365621-n9-k47.txt) | Dominating set of 47 nonominoes | `five-bounds/a365621-n9-k47.txt` |
| [`verify.py`](verify.py) | Checker | `five-bounds/verify_a350547_a365621_a398429.py` |

## Verification

Run `python3 certificates/A365621/verify.py` from the repository root with Python 3.8 or later. The checker uses only the standard library and exits with status zero on success.

Data files are unchanged from the source release. The checker is the part for this sequence of the combined script `verify_a350547_a365621_a398429.py` in the Zenodo record, split out without other changes to the checks.
