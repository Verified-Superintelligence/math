# Certificates

Computational certificates grouped by OEIS sequence, so one sequence can collect results from several publications. Each directory has a README, witnesses in `lower/` or `upper/` according to the direction of the bound, and a `verify.py` that uses only the Python standard library.

A witness establishes a one-sided bound. It leaves open whether the bound is optimal.

| Sequence | Certified bound | Publication |
| --- | --- | --- |
| [A226220](A226220/) | a(11) ≥ 149 at p = 31 | [six-bounds/](../six-bounds/) |
| [A228882](A228882/) | a(10) ≥ 271 | [six-bounds/](../six-bounds/) |
| [A255981](A255981/) | a(8) ≥ 30 | [six-bounds/](../six-bounds/) |
| [A271449](A271449/) | a(8) ≥ 23 | [six-bounds/](../six-bounds/) |
| [A271906](A271906/) | a(15) ≥ 39 | [grid-39/](../grid-39/) |
| [A296994](A296994/) | 100 ≤ a(21) ≤ 101, where the upper bound assumes a(16) = 61. | [six-bounds/](../six-bounds/) |
| [A309370](A309370/) | a(10) ≥ 67, a(11) ≥ 93 | [five-bounds/](../five-bounds/) |
| [A350547](A350547/) | a(9) ≥ 61 | [five-bounds/](../five-bounds/) |
| [A365621](A365621/) | a(9) ≤ 47 | [five-bounds/](../five-bounds/) |
| [A398429](A398429/) | a(17) ≥ 96 | [five-bounds/](../five-bounds/) |
| [A399997](A399997/) | a(18) ≥ 131, a(19) ≥ 145, a(21) ≥ 178 | [six-bounds/](../six-bounds/) |
| [A400437](A400437/) | a(40) ≥ 30 | [five-bounds/](../five-bounds/) |
| [A403325](A403325/) | The order-16 maximum 13,377,431,219,985,545,367,319 is attained. | [determinants-16/](../determinants-16/) |
| [A403326](A403326/) | The order-16 minimum −1,284,359,304,147,477,053,976 is attained. | [determinants-16/](../determinants-16/) |

## Verification

From the repository root, with Python 3.8 or later:

```sh
python3 certificates/verify.py
```

This runs every `A*/verify.py` and prints `ALL OK` when all pass. To check one sequence, run its `verify.py` directly.

## Moved from the publication directories

These files previously lived in `determinants-16/`, `five-bounds/`, `grid-39/` and `six-bounds/`. Each sequence README lists the former path of every file. The old verification commands still work: the scripts left at the old paths run the checkers here and print the same output.
