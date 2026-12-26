# Erdős–Graham Problem #317, Part 2

**Ao Yuan (袁奥)** · v0.3.1-preprint · 26 December 2026 · [MIT](LICENSE)

[v0.3.1 English PDF](manuscript/Erdos317_Part2_v030_Structural_Obstructions.pdf) · [v0.3.1 LaTeX](manuscript/Erdos317_Part2_v030_Structural_Obstructions.tex) · [v0.3.1 中文总览](manuscript/Erdos317_Part2_v030_zh.md) · [v0.2.0 中文讲义 PDF](manuscript/Part2.pdf) · [Audit & Evidence Tiers](AUDIT.md) · [Dead-End Ledger](DEAD_ENDS.md) · [Verified Bibliography & Provenance](SOURCES.md) · [交接与时间轴 / Timeline](HANDOFF.md) · [Version DOI 10.5281/zenodo.25652485](https://doi.org/10.5281/zenodo.25652485) · [Zenodo Concept DOI 10.5281/zenodo.25419344](https://doi.org/10.5281/zenodo.25419344) · [Timestamp Receipt](checks/v0.3.1_zenodo_timestamp_receipt.txt)

**Honest scope & partial results.** [Erdős–Graham Problem #317](https://www.erdosproblems.com/317) asks in its [second part](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/317.lean) whether, for all sufficiently large $n$, every nonzero signed reciprocal sum satisfies

$$\left|\sum_{k=1}^n\frac{\delta_k}{k}\right|>\frac1{L_n},\qquad \delta_k\in\{-1,0,1\},\quad L_n=\operatorname{lcm}(1,\ldots,n).$$

Call $n$ **exceptional** ($n\in E$) if equality $1/L_n$ is attained. **This repository does NOT claim a full resolution of the finiteness of $E$ for all sufficiently large $n$.** Instead, it provides a **self-contained, fully cited** collection of unconditional partial theorems, structural obstructions, exact rational/integer certificates (14 portable scripts), 17 original zero-`sorry` Lean 4.36.0 theorems, and a transparent stop-loss ledger of closed routes.

---

## Summary of Original Results (v0.1.0 – v0.3.1)

| Result | Evidence tier | Self-contained proof & verification |
|---|---|---|
| **Top-band & second-band local obstructions**: $(L_n/p)^2\equiv1\pmod p$, sign lock $\delta_p\varepsilon=t$, concrete LCM failure interface, $L_n/p=2(L_n/(2p))$, $2\delta_p+\delta_{2p}\ne0$, Legendre $+1$ for $p\equiv1\pmod 4$ and $p\equiv1\pmod{24}$, plus $\sqrt{n}$-scale disjointness of highest-prime-power multiple groups. | **Tier 3**: 17 original Lean 4.36.0 theorems, zero `sorry`, standard axioms only, `leanchecker` verified | `lean/Erdos317Part2.lean`, `lean/Bridge.lean`, `lean/Erdos317TopBandLCM.lean`, `lean/Erdos317HighestPowerDisjoint.lean`, `checks/audit.txt` |
| **LCM-plateau spacing & logarithmic sparsity**: up to $X$, exceptions occupy at most $\log X/\log(6/5)+O(1)$ distinct LCM plateaus, and $\sum_{n\in E}1/n<\infty$ (using Fiori–Kadiri–Swidinsky 2022). | **Tier 1** (quantitative PNT) + **Tier 3** (Lean spacing core) | `manuscript/Erdos317_Part2_Sparsity_QR.md`, `manuscript/Part2.pdf`, `lean/Bridge.lean` |
| **Exact finite exclusion through $200{,}000$**: $E\cap[1,200000]=\{1,2,3,4\}$. | **Tier 2**: 18,117 interval certificates + exact integer replay | `scripts/cover.csv`, `scripts/replay.py`, `scripts/check.py` |
| **Five-record short-interval & endpoint-drop bounds**: every large $[X,1.26X]$ has $n$ with $B(n)>\exp((0.1301-o(1))n)$; post-equality drop occurs no earlier than $(8/7-o(1))n$; first equality on a plateau obeys $f(n-1)\ge\exp(-(5/6+o(1))n)$; short-interval counting with $C_7=1177937/6010200$ (Gallagher 1971 / Shao 2014). | **Tier 1** (elementary + PNT proof) + **Tier 2** (exact finite check) | `manuscript/Records_FiveRecord_Bounds_zh.md`, `scripts/verify_317.py` |
| **Corrected CRT bridge factorization**: $L_n=M_nQ_n$ with $M_n=L_{\lfloor n/3\rfloor}D_n$, $\log D_n=O(\sqrt n)$, refuting $L_n=L_{\lfloor n/3\rfloor}Q_n$ ($D_{100}=42$) and exhibiting fake smooth residues $540$ ($n=20$) and $91875$ ($n=30$). | **Tier 1** (identity) + **Tier 2** (exact verification $n\le 500$) | `manuscript/Corrected_Mn_CRT.md`, `scripts/verify_corrected_mn_crt.py` |
| **Self-contained linear-form closure, $1/4$ lattice barrier & Gallai/Heath-Brown reciprocity**: proved exact $\det M_h\ne 0$; A/B valuation divisibility and pure-rational $\gamma\in[0.46467230,0.46467308]$; top-band $p^2$ closure and five-band congruences ($k\ge 19$); Robbins pure-`Fraction` height bounds $0.47694550n$ and $0.47661553n$ yielding $U_{-\sigma}>0.02305n+V_\sigma$; uniform $1/4$ lattice barrier $\limsup(\log\mu_n)/n=1/4$; Gallai $M_Ux=b_U$ vs. $M_Ux=0$ decomposition (Lovász Prob. 5.19) and Heath-Brown binary-rank bound $\rho_n\gg_\varepsilon n^{1/2-\varepsilon}\log n$ (Heath-Brown 1995 / Liu 2025). | **Tier 1** (self-contained proofs) + **Tier 2** (pure `Fraction` & finite controls) | `manuscript/Closure_LinearForm_And_Reciprocity.md`, `manuscript/Erdos317_Part2_v030_Structural_Obstructions.pdf`, `scripts/verify_e317_mixed.py`, `scripts/verify_closure_constants.py`, `scripts/verify_param_130.py`, `scripts/verify_closure_main_theorems.py`, `scripts/verify_e317_reciprocity.py` |
| **$R_{m,h}$ valuation identity, exact $n=168$ spike & multi-kernel HNF collapse**: exact retention cap $c_n(p)$; exact integer spike $(3,3,4)\Rightarrow c_{168}(97)=c_{168}(107)=3$ refuting ratio-only step equality; exact integer HNF proof that scanned multi-kernel lattices have $\det=P_n$ (full CRT collapse); signed-cyclic anti-concentration target (Lagarias 2010 Lemma 2.1). | **Tier 1** (finite identity & algebra) + **Tier 2** (exact refutation & HNF audit) | `manuscript/R_mh_StepFunction_Obstruction.md`, `manuscript/HNF_Multikernel_Audit.md`, `manuscript/SignedCyclic_And_Method_Gaps.md`, `scripts/verify_R_mh_step_function.py`, `scripts/verify_hnf_multikernel.py` |

See [AUDIT.md](AUDIT.md) for evidence tiers, [DEAD_ENDS.md](DEAD_ENDS.md) for the closed-route stop-loss ledger (DE-018 to DE-024), and [SOURCES.md](SOURCES.md) for the complete verified bibliography and originality boundary.

---

## Reproduce All Checks

### 1. Exact Python Verification (14 Portable Scripts, Python 3.10+, SymPy for 6 scripts)

All 14 scripts run portably from the repository root with zero floating-point proof inputs:

```sh
python -B scripts/run_v030_checks.py
```

Recorded output is saved in [`checks/v030_verification.txt`](checks/v030_verification.txt) (`OVERALL_EXIT=0`).

### 2. Lean 4.36.0 Kernel & Axiom Verification (17 Original Theorems)

```sh
cd lean
lake build
lake env lean -E warning Erdos317Part2AxiomCheck.lean
lake env lean -E warning -o .lake/build/lib/lean/Bridge.olean Bridge.lean
lake env lean -E warning -o .lake/build/lib/lean/Erdos317TopBandLCM.olean Erdos317TopBandLCM.lean
lake env lean -E warning -o .lake/build/lib/lean/Erdos317HighestPowerDisjoint.olean Erdos317HighestPowerDisjoint.lean
lake env lean -E warning Audit.lean
lake env leanchecker -v Erdos317Part2
lake env leanchecker -v Bridge
lake env leanchecker -v Erdos317TopBandLCM
lake env leanchecker -v Erdos317HighestPowerDisjoint
```

Or run `python -B lean/rebuild.py <path-to-lake-packages>`. Recorded output is in [`checks/audit.txt`](checks/audit.txt) and [`lean/axioms.txt`](lean/axioms.txt).

---

## Release History & Zenodo Timestamps

- **v0.3.1-preprint** (2026-12-26, [GitHub](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.3.1-preprint)): Zenodo DOI [`10.5281/zenodo.25652485`](https://doi.org/10.5281/zenodo.25652485) (`2026-12-26T09:07:38Z`, [receipt](checks/v0.3.1_zenodo_timestamp_receipt.txt)). Rigor, self-contained derivability, and verified bibliography upgrade: eliminates all dangling internal references, embeds complete step-by-step proofs of $\det M_h\ne 0$, A/B valuation divisibility & $\gamma$ integral, five-band congruences ($k\ge 19$), the $1/4$ lattice barrier, and Gallai/Heath-Brown reciprocity, adds `scripts/verify_e317_mixed.py` (certifying $\gamma\in[0.46467230,0.46467308]$ from scratch) and `scripts/verify_e317_reciprocity.py` (14 portable scripts total), updates the English LaTeX/PDF with a full verified bibliography, and audits all 11 cited arXiv IDs and classical journal citations.
- **v0.3.0-preprint** (2026-12-26, [GitHub](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.3.0-preprint)): Zenodo DOI [`10.5281/zenodo.25651670`](https://doi.org/10.5281/zenodo.25651670) (`2026-12-26T08:34:53Z`, [receipt](checks/v0.3.0_zenodo_timestamp_receipt.txt)).
- **v0.2.0-preprint** (2026-12-23, [GitHub](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.2.0-preprint)): Zenodo DOI [`10.5281/zenodo.25562241`](https://doi.org/10.5281/zenodo.25562241) (`2026-12-23T10:42:17Z`).
- **v0.1.0-preprint** (2026-12-19, [GitHub](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.1.0-preprint)): Zenodo DOI [`10.5281/zenodo.25419345`](https://doi.org/10.5281/zenodo.25419345) (`2026-12-19T14:02:26Z`).

## Citation & AI Disclosure

Use [CITATION.cff](CITATION.cff) for authorship and version metadata and [SHA256SUMS.txt](SHA256SUMS.txt) for file integrity checks. AI assistants assisted with literature triage, verification scripts, Lean 4 tactic drafting, mathematical review, translation, and editorial assembly.
