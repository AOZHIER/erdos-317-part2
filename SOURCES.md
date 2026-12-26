# Sources, Verified Bibliography, and Originality Boundary

Every external theorem, estimate, and preprint referenced in this repository is listed below with verified bibliographic metadata and its exact role.

---

## 1. Problem Origin & Formalization References

1. **P. Erdős and R. L. Graham (1980):** *Old and New Problems and Results in Combinatorial Number Theory*, Monographies de L'Enseignement Mathématique, Vol. 28, Université de Genève, 1980 (Problems #317, #311, and #288).
2. **T. Bloom (ongoing):** Erdős Problems database, Problem #317, [https://www.erdosproblems.com/317](https://www.erdosproblems.com/317).
3. **Google DeepMind (2025–2026):** *Formal Conjectures* repository, [`FormalConjectures/ErdosProblems/317.lean`](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/317.lean) (`erdos_317.variants.claim2`).

---

## 2. Classical & Published Mathematical References (Verified Metadata)

4. **L. Theisinger (1915):** *Bemerkung über die harmonische Reihe*, Monatshefte für Mathematik und Physik 26 (1915), 132–134. *(Harmonic-denominator obstruction background.)*
5. **J. Kürschák (1918):** *A harmonikus sorról*, Mathematikai és Physikai Lapok 27 (1918), 299–300. *(2-adic obstruction for partial harmonic sums.)*
6. **H. Robbins (1955):** *A remark on Stirling's formula*, Amer. Math. Monthly 62 (1955), no. 1, 26–29. *(Explicit Stirling remainder bounds used in `manuscript/Closure_LinearForm_And_Reciprocity.md` §4 and `scripts/verify_closure_constants.py`.)*
7. **J. B. Rosser and L. Schoenfeld (1962):** *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), no. 1, 64–94. *(Classical explicit Chebyshev bounds.)*
8. **P. X. Gallagher (1971):** *A larger sieve*, Acta Arith. 18 (1971), no. 1, 77–81. *(Counting framework underlying the single-endpoint short-interval $C_7$ bound in `manuscript/Records_FiveRecord_Bounds_zh.md` §3.)*
9. **L. Lovász (1979 / 1993):** *Combinatorial Problems and Exercises*, North-Holland (Problem 5.19 / 5.17, *Gallai's even-degree vertex partition theorem*). *(Used via its $\mathbb{F}_2$-linear-algebra proof in `manuscript/Closure_LinearForm_And_Reciprocity.md` §6.)*
10. **M. Hata (1993):** *Rational approximations to $\pi$ and some other numbers*, Acta Arith. 63 (1993), 335–349. *(Background for rational linear forms with common-factor reduction.)*
11. **D. R. Heath-Brown (1995):** *A mean value estimate for real character sums*, Acta Arith. 72 (1995), no. 3, 235–275. *(Quadratic large sieve applied to odd squarefree moduli in the deterministic binary-rank bound, `manuscript/Closure_LinearForm_And_Reciprocity.md` §6.)*
12. **G. Rhin and C. Viola (1996, 2001):** *On a permutation group related to $\zeta(2)$*, Acta Arith. 77 (1996), no. 1, 23–56; *The group structure for $\zeta(3)$*, Acta Arith. 97 (2001), no. 3, 269–293. *(Denominator-reduction and dual-expansion methodology.)*
13. **J. C. Lagarias (2010):** *Cyclic systems of simultaneous congruences*, Int. J. Number Theory 6 (2010), no. 2, 219–245; [arXiv:0712.3954](https://arxiv.org/abs/0712.3954). *(Lemma 2.1 supplies the standard equivalence between cyclic congruences and cleared-denominator reciprocal sums used in `manuscript/SignedCyclic_And_Method_Gaps.md` §1.)*
14. **X. Shao (2014):** *Polynomial values modulo primes on average and sharpness of the larger sieve*, [arXiv:1409.7160](https://arxiv.org/abs/1409.7160). *(Theorem 1.1 cited for the larger-sieve counting principle in `manuscript/Records_FiveRecord_Bounds_zh.md` §3.)*
15. **R. Alweiss and S. Luo (2017):** *Bounded gaps between primes in short intervals*, [arXiv:1707.05437](https://arxiv.org/abs/1707.05437). *(Short-interval prime gap exponent $\theta = 0.525$ cited in `manuscript/Records_FiveRecord_Bounds_zh.md` §4.)*
16. **J. Büthe (2018):** *An analytic method for bounding $\psi(x)$*, Math. Comp. 87 (2018), no. 312, 1991–2009. *(Explicit Chebyshev estimates.)*
17. **P. Dusart (2018):** *Explicit estimates of some functions over primes*, Ramanujan J. 45 (2018), 227–251. *(Explicit prime-counting estimates.)*
18. **A. Fiori, H. Kadiri, and J. Swidinsky (2022):** *Sharper bounds for the Chebyshev function $\psi(x)$*, [arXiv:2204.02588](https://arxiv.org/abs/2204.02588). *(Quantitative Prime Number Theorem error term used for the bounded-error plateau count and $\sum_{n \in E} 1/n < \infty$ in `manuscript/Erdos317_Part2_Sparsity_QR.md` and `manuscript/Part2.pdf`.)*
19. **Z. Liu (2025):** *Explicit quadratic large sieve inequality*, [arXiv:2505.09637](https://arxiv.org/abs/2505.09637). *(Equation (10) cited alongside Heath-Brown 1995 in `manuscript/Closure_LinearForm_And_Reciprocity.md` §6.)*

---

## 3. Recent 2026 Preprints & External Notes (Audited & Separated from Unconditional Proofs)

All 2026 arXiv preprints below were verified against `export.arxiv.org` and are cited strictly for transfer-barrier analysis (`manuscript/SignedCyclic_And_Method_Gaps.md`) or explicitly labeled optional external inputs (`manuscript/Records_FiveRecord_Bounds_zh.md` §4). **None is used to prove eventual strictness.**

20. **E. Croot, J. Mao, and C. H. Yip (2026):** *Hilbert cubes in sets with arithmetic properties*, [arXiv:2603.14654](https://arxiv.org/abs/2603.14654).
21. **F. Brown (2026):** *Mellin transforms, transfinite diameter and rational approximations of integrals*, [arXiv:2604.20741](https://arxiv.org/abs/2604.20741).
22. **E. Croot, J. Mao, C. Pohoata, and C. H. Yip (2026):** *A sharp inverse theorem for the quadratic large sieve*, [arXiv:2607.15311](https://arxiv.org/abs/2607.15311).
23. **X. Hu (2026):** *Factorial residues modulo a prime: beyond the square-root bound*, [arXiv:2608.01781](https://arxiv.org/abs/2608.01781).
24. **T. Prellberg (2026):** *Three Irrationality Results for the Dilogarithm: Rhin–Viola and Viola–Zudilin Constructions at $-1/4$, $1/5$, and $-1/3$*, [arXiv:2609.06895](https://arxiv.org/abs/2609.06895).
25. **R. Li (2026):** *Large value estimates for Dirichlet polynomials and trilinear sums over short intervals*, [arXiv:2610.18923](https://arxiv.org/abs/2610.18923). *(Cited only as an optional external input in `manuscript/Records_FiveRecord_Bounds_zh.md` §4; Sections 1–3 do not depend on it.)*
26. **J. M. Grau and R. Sánchez Galán (2026):** *Size and counting bounds for Giuga's primality conjecture*, [arXiv:2612.08266](https://arxiv.org/abs/2612.08266).
27. **External `isitsolved.com` notes (`iis:2612.00596`, `iis:2612.00600`):** Cited explicitly as external computational/density-one context (e.g., eq. (1) of `iis:2612.00600` is credited when generalized to prime-power $D(n,m)$ in `manuscript/Records_FiveRecord_Bounds_zh.md` §1). **No third-party Lean source files from `isitsolved.com` are redistributed in this repository.**

---

## 4. Original Contributions of This Repository

Subject to ordinary mathematical peer review, this repository claims originality for the following assembled contributions:

1. **v0.1.0–v0.2.0 core:** LCM-plateau spacing & logarithmic sparsity ($\le \log X/\log(6/5) + O(1)$ plateaus and $\sum_{n \in E} 1/n < \infty$), top-band and $p \equiv 1 \pmod{24}$ second-band quadratic-reciprocity obstructions, global Jacobi cancellation, 10 initial Lean 4.36.0 theorems, and the exact 18,117-interval certificate excluding $E \cap [1, 200000] = \{1, 2, 3, 4\}$.
2. **v0.3.0–v0.3.1 Lean 4.36.0 expansion (17 original theorems across 4 original modules):** top-band failure contrapositive and concrete `lcm(1..n)` specialization, top-band sign locking ($\delta_p \varepsilon = t$), second-band quotient identity $L_n/p = 2(L_n/(2p))$ and $2\delta_p + \delta_{2p} \ne 0$, and $\sqrt{n}$-scale disjointness of highest-prime-power multiple groups. All 17 theorems pass `lake env lean -E warning` and `lake env leanchecker -v` with zero `sorry` and standard axioms only.
3. **Five-record short-interval & endpoint-drop bounds:** $[X, 1.26X]$ witness $B(n) > \exp((0.1301 - o(1))n)$, post-equality persistence $(8/7 - o(1))n$, first-equality jump $f(n-1) \ge \exp(-(5/6 + o(1))n)$, and $C_7 = 1177937/6010200$ short-interval counting (`manuscript/Records_FiveRecord_Bounds_zh.md`, `scripts/verify_317.py`).
4. **Corrected CRT bridge factorization:** $L_n = M_n Q_n$ with $M_n = L_{\lfloor n/3 \rfloor} D_n$, $\log D_n = O(\sqrt n)$, explicit counterexamples $D_{100} = 42$ and fake smooth residues $540 / 91875$ (`manuscript/Corrected_Mn_CRT.md`, `scripts/verify_corrected_mn_crt.py`).
5. **Self-contained linear-form, five-band, $1/4$-lattice, and reciprocity package:** exact determinant $\det M_h \ne 0$, A/B valuation rules and pure-rational $\gamma \in [0.46467230, 0.46467308]$ certificate, top-band $p^2$ closure and five-band congruences ($k \ge 19$), pure-`Fraction` Robbins height bounds ($0.47694550n$, $0.47661553n$), uniform $1/4$ top-band lattice barrier, and Gallai non-homogeneous vs. homogeneous rank obstruction (`manuscript/Closure_LinearForm_And_Reciprocity.md`, `scripts/verify_e317_mixed.py`, `scripts/verify_closure_constants.py`, `scripts/verify_param_130.py`, `scripts/verify_e317_reciprocity.py`).
6. **$R_{m,h}$ valuation identity, $n=168$ spike refutation, and multi-kernel HNF collapse audit:** exact top-band retention cap $c_n(p)$, exact integer spike $(3,3,4) \Rightarrow c_{168}(97) = c_{168}(107) = 3$, and exact integer HNF proof that the scanned multi-kernel lattice has determinant $P_n$ and collapses to the full CRT lattice (`manuscript/R_mh_StepFunction_Obstruction.md`, `manuscript/HNF_Multikernel_Audit.md`, `scripts/verify_R_mh_step_function.py`, `scripts/verify_hnf_multikernel.py`).

## 5. Transparency & AI Disclosure

Author: **Ao Yuan (袁奥)**. AI coding and proof-exploration assistants were used for literature triage, exact verification script drafting, Lean 4 tactic drafting, mathematical review, translation, and editorial assembly. All finite arithmetic checks run deterministically in pure Python integer/rational arithmetic (zero floating-point proof inputs), and all 17 Lean 4.36.0 theorems are verified by the Lean kernel and `leanchecker` with zero `sorry` and standard axioms only.
