# Sources, Provenance, and Originality Boundary

## Mathematical Background & Literature Attribution

- P. Erdős and R. L. Graham, *Old and New Problems and Results in Combinatorial Number Theory* (1980), Problems #317, #311, and #288; [`erdosproblems.com/317`](https://www.erdosproblems.com/317); Google DeepMind *Formal Conjectures* (`ErdosProblems/317.lean`).
- H. Robbins (1955), *A remark on Stirling's formula*, Amer. Math. Monthly 62, 26–29 (explicit Stirling remainder bounds used in the pure-rational height certificate).
- J. C. Lagarias, *Cyclic systems of simultaneous congruences*, [arXiv:0712.3954](https://arxiv.org/abs/0712.3954) (standard cyclic congruence / cleared-denominator reciprocal equivalence; cited explicitly as background for the signed-cyclic reformulation).
- Quantitative Prime Number Theorem with explicit error terms (e.g., Fiori–Kadiri–Swidinsky, [arXiv:2204.02588](https://arxiv.org/abs/2204.02588)), Rosser–Schoenfeld, Büthe, and Dusart for Chebyshev estimates.
- Gallagher's larger sieve counting framework (see e.g., X. Shao, [arXiv:1409.7160](https://arxiv.org/abs/1409.7160)) and Alweiss–Luo ([arXiv:1707.05437](https://arxiv.org/abs/1707.05437)) for short-interval prime gap inputs.
- Hata, Rhin–Viola, Sondow, and Zudilin for rational linear forms and denominator-reduction methods; Theisinger and Kürschák for harmonic-denominator obstructions; Heath-Brown for binary-rank lower bounds.

## Explicit Separation from External Preprints & Third-Party Code

- External computational or density-one notes (including `isitsolved.com` receipts `2612.00596` / `2612.00600` and related December 2026 preprints) are cited strictly as external context and **never** promoted as proofs of eventual strictness.
- No third-party Lean source files are redistributed in this release: all four Lean 4.36.0 modules (`Erdos317Part2.lean`, `Bridge.lean`, `Erdos317TopBandLCM.lean`, `Erdos317HighestPowerDisjoint.lean`) and all 17 verified theorems are authored independently for this repository.

## Original Contributions of This Repository

Subject to ordinary mathematical peer review, this repository claims originality for the following assembled contributions:

1. **v0.1.0–v0.2.0 core**: LCM-plateau spacing & logarithmic sparsity ($\le \log X/\log(6/5)+O(1)$ plateaus and $\sum_{n\in E}1/n<\infty$), top-band and $p\equiv1\pmod{24}$ second-band quadratic-reciprocity obstructions, global Jacobi cancellation, 10 initial Lean 4.36.0 theorems, and the exact 18,117-interval certificate excluding $E\cap[1,200000]=\{1,2,3,4\}$.
2. **v0.3.0 Lean 4.36.0 expansion (7 new original theorems, 17 total)**: top-band failure contrapositive and concrete `lcm(1..n)` specialization, top-band sign locking ($\delta_p\varepsilon=t$), second-band quotient identity $L_n/p=2(L_n/(2p))$ and $2\delta_p+\delta_{2p}\ne0$, and $\sqrt{n}$-scale disjointness of highest-prime-power multiple groups.
3. **Five-record short-interval & endpoint-drop bounds**: $[X,1.26X]$ witness $B(n)>\exp((0.1301-o(1))n)$, post-equality persistence $(8/7-o(1))n$, first-equality jump $f(n-1)\ge\exp(-(5/6+o(1))n)$, and $C_7=1177937/6010200$ short-interval counting.
4. **Corrected CRT bridge factorization**: $L_n=M_nQ_n$ with $M_n=L_{\lfloor n/3\rfloor}D_n$, $\log D_n=O(\sqrt n)$, explicit counterexamples $D_{100}=42$ and fake smooth residues $540/91875$.
5. **Top-band $p^2$ linear-form closure & $(19,56,130)$ pure-rational Robbins certificate**: exact algebraic proof of $p^2\mid Z_d-(L_n/p)q_d$ after admissible cancellation, pure-`Fraction` height bounds $0.47694550n$ and $0.47661553n$ (conditional on the quoted $\gamma$ interval), and Gallai non-homogeneous vs. homogeneous rank-obstruction framing.
6. **$R_{m,h}$ valuation identity, $n=168$ spike refutation, and multi-kernel HNF collapse audit**: exact top-band retention cap $c_n(p)$, exact integer spike $(3,3,4)\Rightarrow c_{168}(97)=c_{168}(107)=3$, and exact integer HNF proof that the scanned multi-kernel lattice has determinant $P_n$ and collapses to the full CRT lattice.

## Transparency & AI Disclosure

Author: **Ao Yuan (袁奥)**. AI coding and proof-exploration assistants were used for literature triage, exact verification script drafting, Lean 4 tactic drafting, mathematical review, translation, and editorial assembly. All finite arithmetic checks run deterministically in pure Python integer/rational arithmetic (zero floating-point proof inputs), and all 17 Lean 4.36.0 theorems are verified by the Lean kernel and `leanchecker` with zero `sorry` and standard axioms only.
