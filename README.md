# A 30-point counterexample to the Aichholzer–García–Orden–Ramos conjecture

[Read the paper (PDF)](halving-lines-counterexample.pdf) · [LaTeX source](main.tex) · [Coordinates](points.csv) · [Halving pairs](halving-pairs.txt)

Does every straight-line drawing of a complete graph with the fewest possible crossings also have the most halving lines? [Aichholzer, García, Orden and Ramos](https://arxiv.org/pdf/math/0608610#page=12) posed this question. [Rodrigo et al., Conjecture 1](https://www.mdpi.com/2075-1680/14/1/62) state the implication explicitly.

**The answer is no.** Each configuration below consists of 30 points in the plane, no three collinear. A halving line passes through two of the points and leaves 14 on each side.

| Configuration | Crossing pairs of edges | Halving lines | Smallest absolute determinant |
|:---|---:|---:|---:|
| A | 9,726 | 69 | 2 |
| B | 9,758 | 70 | 74 |

[Cetina et al., Theorem 2](https://arxiv.org/pdf/1009.4736#page=2) established that 9,726 is the minimum number of rectilinear crossings for $K_{30}$. Thus A minimizes crossings. B has one more halving line, so A cannot maximize their number. The coordinates of A come from [Rhys Chappell’s archive](https://github.com/rhyschappell/rcn-records/blob/main/records/n030.asc).

Section 3 shows that **every** crossing minimizer on 30 points has 69 halving lines. The construction of B and the [upper bound of Ábrego et al.](https://arxiv.org/pdf/1102.5065#page=11) give $70 \le H_{30} \le 72$. The exact maximum remains undetermined by this argument.

## Reproduce the counts

Run these commands in the repository directory with Python 3.8 or later. All checks use the standard library.

```sh
python3 -B verify.py
python3 -B dual.py
python3 -B -m unittest -v test_certificate
```

- [verify.py](verify.py) uses integer determinants to check all 4,060 triples and count the points on either side of each of the 435 lines. It counts segment crossings directly and checks the result against equation (3).
- [dual.py](dual.py) reads [points.csv](points.csv) and uses exact rational arithmetic to count central exchanges in a sweep of the dual lines. It checks the crossing counts by classifying all 27,405 four-point subsets.
- [test_certificate.py](test_certificate.py) compares the coordinates with Table 2 in the LaTeX source and checks both programs against Table 1 and the complete lists of halving pairs.

Run `python3 -B verify.py --pairs` to reproduce [halving-pairs.txt](halving-pairs.txt). Labels begin at 1. Each line is directed from the first listed endpoint to the second.

The computations verify the two drawings. The universal crossing minimum comes from the cited theorem. The proof is independent of the search that produced B.

## Citation and reuse

Anthony Salmaci, *A 30-point counterexample to the Aichholzer–García–Orden–Ramos conjecture* (2026). See [CITATION.cff](CITATION.cff) for citation metadata.

The paper and its LaTeX source are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Python code is available under the [MIT License](LICENSE-MIT.txt). See [LICENSE.txt](LICENSE.txt) for the scope of each license.
