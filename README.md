# Verified Superintelligence · Mathematics

Released mathematical results by Devin Liu at Verified Superintelligence, Inc.: preprints, computational certificates and Lean formalizations. Each entry links to a versioned publication and to the evidence for checking it offline.

## Catalogue

| Research | Area | Preprint | Certificates | Lean | Palomar |
| --- | --- | --- | --- | --- | --- |
| Extremal determinants of Hessenberg–Toeplitz matrices at order 16 | Linear algebra | [hessenberg-toeplitz](preprints/hessenberg-toeplitz/) · [v1.2](https://doi.org/10.5281/zenodo.25125745) | [determinants-16/](determinants-16/) | — | — |
| New bounds for six OEIS sequences | Combinatorics | [Dataset v1.0](https://doi.org/10.5281/zenodo.25162849) | [six-bounds/](six-bounds/) | — | — |
| Improved bounds for five extremal problems in the OEIS | Combinatorics, additive number theory | [five-oeis-extremal-bounds](preprints/five-oeis-extremal-bounds/) · [v1](https://doi.org/10.5281/zenodo.25098600) | [five-bounds/](five-bounds/) | — | — |
| A 39-point subset of the 15 × 15 grid with no isosceles right triangle | Discrete geometry | [isosceles-right-triangle-free-grid](preprints/isosceles-right-triangle-free-grid/) · [v1](https://doi.org/10.5281/zenodo.25073611) | [grid-39/](grid-39/) | — | — |
| Union-free families on 12 and 13 points: block packing and two lower bounds | Combinatorics | [union-free-families](preprints/union-free-families/) · [v1](https://doi.org/10.5281/zenodo.25262582) | — | [lean/](lean/) | — |

A dash means that nothing has been released in that column.

## Status of each result

### Published

All five entries above are public on Zenodo with a DOI: four preprints and one dataset.

[OEIS A296994](https://oeis.org/A296994) now cites the six-sequence dataset and the [verification programs](certificates/A296994/). On [December 27, 2026](https://oeis.org/history?seq=A296994), OEIS approved Devin Liu’s correction removing 98 as the value of a(21). The exact value remains open.

### Computationally certified

A witness establishes a one-sided bound. It leaves open whether the bound is optimal.

| Sequence | Certified bound | Certificate |
| --- | --- | --- |
| [A403325](https://oeis.org/A403325), [A403326](https://oeis.org/A403326) | The order-16 maximum 13,377,431,219,985,545,367,319 and minimum −1,284,359,304,147,477,053,976 are attained. Extremality rests on the enumeration in the preprint. | [certificates/A403325/](certificates/A403325/), [certificates/A403326/](certificates/A403326/) |
| [A296994](https://oeis.org/A296994) | a(21) ≥ 100. Also a(21) ≤ 101, assuming a(16) = 61. | [certificates/A296994/](certificates/A296994/) |
| [A228882](https://oeis.org/A228882) | a(10) ≥ 271 | [certificates/A228882/](certificates/A228882/) |
| [A226220](https://oeis.org/A226220) | a(11) ≥ 149 at p = 31 | [certificates/A226220/](certificates/A226220/) |
| [A399997](https://oeis.org/A399997) | a(18) ≥ 131, a(19) ≥ 145, a(21) ≥ 178 | [certificates/A399997/](certificates/A399997/) |
| [A255981](https://oeis.org/A255981) | a(8) ≥ 30 | [certificates/A255981/](certificates/A255981/) |
| [A271449](https://oeis.org/A271449) | a(8) ≥ 23 | [certificates/A271449/](certificates/A271449/) |
| [A350547](https://oeis.org/A350547) | a(9) ≥ 61 | [certificates/A350547/](certificates/A350547/) |
| [A365621](https://oeis.org/A365621) | a(9) ≤ 47 | [certificates/A365621/](certificates/A365621/) |
| [A398429](https://oeis.org/A398429) | a(17) ≥ 96 | [certificates/A398429/](certificates/A398429/) |
| [A309370](https://oeis.org/A309370) | a(10) ≥ 67, a(11) ≥ 93 | [certificates/A309370/](certificates/A309370/) |
| [A400437](https://oeis.org/A400437) | a(40) ≥ 30 | [certificates/A400437/](certificates/A400437/) |
| [A271906](https://oeis.org/A271906) | a(15) ≥ 39 | [certificates/A271906/](certificates/A271906/) |

### Lean-verified

Formalizations live in [`lean/`](lean/) with a pinned Lean toolchain and Mathlib.

| Sequence | Verified statement | Lean |
| --- | --- | --- |
| [A347025](https://oeis.org/A347025) | The block packing theorem for union-free families, a(12) ≥ 1034 and a(13) ≥ 1958 | [lean/](lean/) |

### Palomar-registered

None yet.

### Open conjectures

- The formula proposed for [A403325](https://oeis.org/A403325) for all n ≥ 11 in the Hessenberg–Toeplitz preprint.
- Whether [A296994](https://oeis.org/A296994)(21) is 100 or 101, given a(16) = 61.

## Verification

From the repository root, with Python 3.8 or later. All checks use the standard library and exit with status zero on success.

```sh
python3 certificates/verify.py
```

This runs the checker for every sequence and prints `ALL OK`. The commands cited by the released versions still work and print the same output as before:

```sh
python3 determinants-16/verify.py
python3 grid-39/verify.py
python3 five-bounds/verify.py
sh six-bounds/verify.sh
```

## Layout

| Path | Contents |
| --- | --- |
| `preprints/` | One directory per preprint, named for its mathematics, with the deposited PDF |
| `certificates/` | Witnesses and checkers grouped by OEIS sequence |
| `lean/` | Lean library `VSI`, self-contained challenge statements and submission metadata |
| `determinants-16/`, `five-bounds/`, `grid-39/`, `six-bounds/` | Publication directories cited by the released versions. Their READMEs map each former file to its place in `certificates/`, and their verification scripts still run. |

`sh six-bounds/verify.sh` also requires a POSIX shell.

## Citation and reuse

Cite the version linked in the catalogue. [CITATION.cff](CITATION.cff) lists the DOIs. Publications, certificate data and the verification materials released with them are available under [Creative Commons Attribution 4.0 International](LICENSES/CC-BY-4.0.md). Other code, including the Lean sources, is under the [Apache License 2.0](LICENSE). Each publication directory credits the source and identifies changes.
