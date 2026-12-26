# Publication Audit (v0.3.1-preprint)

## Main Theorem & Result Inventory

| Result | Statement | Evidence tier | Self-contained proof & verification |
|---|---|---|---|
| Top-band congruence & sign lock | $(L_n/p)^2\equiv1\pmod p$, $\delta_p\varepsilon=t$, and failure contrapositive for $p\in(n/2,n]$ | Tier 3 (Lean 4.36.0 kernel) | `lean/Erdos317Part2.lean`, `lean/Bridge.lean`, `lean/Erdos317TopBandLCM.lean` |
| Second-band obstruction | $L_n/p=2(L_n/(2p))$, $2\delta_p+\delta_{2p}\ne0$, and Legendre $+1$ for $p\equiv1\pmod{24}$ | Tier 3 (Lean 4.36.0 kernel) | `lean/Erdos317Part2.lean`, `lean/Bridge.lean` |
| Highest-power disjointness | $\sqrt{n}$-scale disjointness of coprime highest-prime-power multiple groups | Tier 3 (Lean 4.36.0 kernel) | `lean/Erdos317HighestPowerDisjoint.lean` |
| Plateau spacing & sparsity | $\le \log X/\log(6/5)+O(1)$ exceptional plateaus up to $X$; $\sum_{n\in E} 1/n<\infty$ (via Fiori–Kadiri–Swidinsky 2022) | Tier 1 (analytic proof) + Tier 3 (Lean core) | `manuscript/Erdos317_Part2_Sparsity_QR.md`, `manuscript/Part2.pdf`, `lean/Bridge.lean` |
| Finite exclusion through $200{,}000$ | $E\cap[1,200000]=\{1,2,3,4\}$ via 18,117 interval certificates | Tier 2 (exact integer replay) | `scripts/cover.csv`, `scripts/replay.py`, `scripts/check.py` |
| Five-record short-interval bounds | $[X,1.26X]$ contains $B(n)>\exp((0.1301-o(1))n)$; post-equality drop $\ge(8/7-o(1))n$; first-equality jump $f(n-1)\ge\exp(-(5/6+o(1))n)$; $C_7=1177937/6010200$ short-interval counting (Gallagher 1971 / Shao 2014) | Tier 1 (self-contained proof) + Tier 2 (exact finite checks) | `manuscript/Records_FiveRecord_Bounds_zh.md`, `scripts/verify_317.py` |
| Corrected CRT factorization | $L_n=M_nQ_n$ with $M_n=L_{\lfloor n/3\rfloor}D_n$, $\log D_n=O(\sqrt n)$, $D_{100}=42$, and fake smooth residues $540/91875$ | Tier 1 (identity) + Tier 2 (exact verification $n\le 500$) | `manuscript/Corrected_Mn_CRT.md`, `scripts/verify_corrected_mn_crt.py` |
| Exact determinant, A/B common factor $\gamma$, five-band $p^2$ closure & $(19,56,130)$ Robbins heights | Proved $\det M_h\ne 0$; proved A/B divisibility and pure-rational $\gamma\in[0.46467230,0.46467308]$; proved $p^2\mid Z_d-(L_n/p)q_d$ and all five-band congruences ($k\ge 19$); pure-`Fraction` Robbins height bounds $0.47694550n$ and $0.47661553n$ yielding $U_{-\sigma}>0.02305n+V_\sigma$ | Tier 1 (self-contained proof) + Tier 2 (pure `Fraction` certificates) | `manuscript/Closure_LinearForm_And_Reciprocity.md` §§1–4, `scripts/verify_e317_mixed.py`, `scripts/verify_closure_constants.py`, `scripts/verify_param_130.py`, `scripts/verify_closure_main_theorems.py` |
| Uniform $1/4$ top-band lattice barrier | $\limsup_{n\to\infty}(\log\mu_n)/n = 1/4$ unconditionally | Tier 1 (self-contained proof) + Tier 2 (shortest vectors $n=3..46$) | `manuscript/Closure_LinearForm_And_Reciprocity.md` §5, `scripts/verify_e317_mixed.py` |
| Gallai reciprocity decomposition & binary-rank obstruction | Non-homogeneous $M_Ux=b_U$ vs. homogeneous $M_Ux=0$ comparison (Lovász Prob. 5.19); deterministic rank bound $\rho_n\gg_\varepsilon n^{1/2-\varepsilon}\log n$ (Heath-Brown 1995 / Liu 2025) | Tier 1 (self-contained proof) + Tier 2 (finite controls $n\le 256$) | `manuscript/Closure_LinearForm_And_Reciprocity.md` §6, `scripts/verify_e317_reciprocity.py` |
| $R_{m,h}$ valuation identity & $n=168$ spike | Exact $c_n(p)=\max\{0,\min(v_p(Q),v_p(L_n^2I),v_p(L_n^2P)-1)\}$ and exact spike $(3,3,4)\Rightarrow c_{168}(p)=3$ at $p=97,107$ | Tier 1 (finite identity) + Tier 2 (exact refutation) | `manuscript/R_mh_StepFunction_Obstruction.md`, `scripts/verify_R_mh_kernel.py`, `scripts/verify_R_mh_step_function.py` |
| Signed-cyclic identity & multi-kernel HNF audit | Exact $M\sum_{p\in T_n}\varepsilon_p/p - E/P = k\in\mathbb Z$ ($(k,M)=1$, $k\ne 0$, Lagarias 2010 Lemma 2.1); multi-kernel HNF determinant equals $P_n$ (full CRT collapse) | Tier 1 (algebra) + Tier 2 (exact HNF audit) | `manuscript/SignedCyclic_And_Method_Gaps.md`, `manuscript/HNF_Multikernel_Audit.md`, `scripts/verify_hnf_multikernel.py` |

## Honest Boundary & Citation Discipline

- This repository **does not** claim a proof of eventual strictness for Erdős–Graham Problem #317 Part 2 for all sufficiently large $n$.
- Every theorem and lemma in `v0.3.1-preprint` is self-contained inside this repository with zero dangling references to external unpublished notes; every external theorem or bound used is cited with verified bibliographic details in [`SOURCES.md`](SOURCES.md) and `\begin{thebibliography}` of `manuscript/Erdos317_Part2_v030_Structural_Obstructions.tex`.
- All 17 Lean 4.36.0 theorems across `Erdos317Part2.lean`, `Bridge.lean`, `Erdos317TopBandLCM.lean`, and `Erdos317HighestPowerDisjoint.lean` are original to this repository, contain zero `sorry` / `axiom` / `native_decide`, pass `lake env leanchecker -v`, and depend only on standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).
- Conditional directions (GRH/RH, Vojta, ERH, Schanuel, and optional unrefereed 2026 short-interval preprints) are strictly separated from unconditional theorems.

## Reproducibility

- Python verification: `python -B scripts/run_v030_checks.py` runs all **14** portable exact-arithmetic scripts (zero floating-point proof inputs) and writes `checks/v030_verification.txt` ending in `OVERALL_EXIT=0`.
- Lean 4.36.0 verification: `lean/rebuild.py <path-to-lake-packages>` compiles all four modules with `-E warning`, verifies all 17 theorems via `Audit.lean` and `leanchecker -v`, and checks zero forbidden tokens. Recorded output is in `checks/audit.txt` and `lean/axioms.txt`.
