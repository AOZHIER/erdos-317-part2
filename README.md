# Erdős–Graham Problem #317, Part 2

**Ao Yuan (袁奥)** · v0.2.0-preprint · 23 December 2026 · [MIT](LICENSE)

[中文学习讲义 PDF](manuscript/Part2.pdf) · [English paper](manuscript/Erdos317_Part2_Sparsity_QR.md) · [LaTeX](manuscript/Erdos317_Part2_Sparsity_QR.tex) · [交接与时间轴 / Timeline](HANDOFF.md) · [Version DOI 10.5281/zenodo.25562241](https://doi.org/10.5281/zenodo.25562241) · [Zenodo versions](https://doi.org/10.5281/zenodo.25419344)

**Partial results.** [Problem 317](https://www.erdosproblems.com/317) asks in its [second part](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/317.lean) whether, for all sufficiently large $n$, every nonzero signed harmonic sum satisfies

$$\left|\sum_{k=1}^n\frac{\delta_k}{k}\right|>\frac1{L_n},\qquad \delta_k\in\{-1,0,1\},\quad L_n=\operatorname{lcm}(1,\ldots,n).$$

Call $n$ exceptional if equality is possible. The general finiteness of the exceptional set $E$ remains unresolved here.

## Results and evidence

| Result | Evidence |
|---|---|
| For every top-band prime $n/2<p\le n$, an exception forces $(L_n/p)^2\equiv1\pmod p$. For exceptions $n<m$ on distinct plateaus, the product of primes in $(m/2,n]$ is strictly smaller than $(L_m/L_n)^2$. | [Six original theorems](lean/Erdos317Part2.lean) and [four new theorems](lean/Bridge.lean) starting at the rational equality |
| The Legendre symbol of $L_n/p$ must be $+1$ for top-band primes congruent to 1 modulo 4, and for $2p\le n<3p$ when $p\equiv1\pmod{24}$. | [Lean signatures and axiom audit](checks/audit.txt). The global Jacobi product is proved in the paper. |
| Up to $X$, exceptions occupy at most $\log X/\log(6/5)+O(1)$ distinct LCM plateaus. Also $\sum_{n\in E}1/n<\infty$. | [Analytic proof](manuscript/Erdos317_Part2_Sparsity_QR.md) with the quantitative prime number theorem, also on pp. 3–4 and 8 of the [Chinese notes](manuscript/Part2.pdf) |
| $E\cap[1,200000]=\{1,2,3,4\}$. | [18,117 interval certificates](scripts/cover.csv) and [independent exact integer replay](scripts/replay.py), outside Lean |

The [revision history](HANDOFF.md) explains why the bounded error in the count needs a quantitative estimate and why the density-one claim about the denominator of $H_n$ in the first version was removed.

## Reproduce the checks

From the repository root with Python 3.10 or later, keep assertions enabled. The first two scripts use the standard library. The third uses SymPy 1.14 and regenerates the certificate in memory to compare against the supplied file.

~~~sh
python -B scripts/verify_erdos317_part2.py
python -B scripts/replay.py
python -B scripts/check.py
~~~

See [recorded results](checks/finite.txt). For Lean 4.36.0 with dependencies available, run the following from the lean directory. The default build covers the original library. Compile the new module explicitly before the combined audit.

~~~sh
cd lean
lake build
lake env lean -E warning Erdos317Part2AxiomCheck.lean
lake env lean -E warning -o .lake/build/lib/lean/Bridge.olean Bridge.lean
lake env lean -E warning Audit.lean
lake env leanchecker -v Erdos317Part2
lake env leanchecker -v Bridge
~~~

[Cached rebuild script](lean/rebuild.py) accepts the path to an existing Lake packages directory containing prebuilt libraries. The [audit](checks/audit.txt) used Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. All ten public theorems depend only on the three standard axioms listed there. The analytic arguments and finite data are checked separately.

## Release and archive

[GitHub v0.2.0-preprint](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.2.0-preprint) was published on 2026-12-23 at 10:42:10 UTC. [Zenodo record 25562241](https://zenodo.org/records/25562241) was created at 10:42:17 UTC. The [archived source](https://github.com/AOZHIER/erdos-317-part2/tree/v0.2.0-preprint) is commit [457b6cc](https://github.com/AOZHIER/erdos-317-part2/commit/457b6ccad1500f2ed22e40b06bce5f4259e0669c). The main branch includes the DOI and timestamp added after archiving.

## Citation and disclosure

Use [CITATION.cff](CITATION.cff) for authorship and version metadata. [SHA256SUMS.txt](SHA256SUMS.txt) covers the distributed files except the manifest itself. AI assistants helped with literature checks, code, tactic drafting, mathematical review, translation and exposition.
