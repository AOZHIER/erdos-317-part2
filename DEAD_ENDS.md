# Dead-End Ledger and Stop-Loss Record (Erdős #317 Part 2)

Each entry records the claim tested, exact failure or barrier, and disposition so subsequent researchers do not repeat closed paths.

## DE-018. Single-point Giuga reduction

- **Claim tested.** Reduce a putative endpoint to $L_{p-1}\equiv\pm 1\pmod p$ and force a contradiction for every large endpoint.
- **Exact failure.** Reaches the open OEIS A178629-type barrier; yields a necessary congruence but no all-endpoint exclusion.
- **Disposition.** Retained as a top-band obstruction; a genuinely cross-prime invariant is required.

## DE-019. Uniform top-band lattice height

- **Claim tested.** Use the two-dimensional top-band lattice to construct a short vector of height $\exp((1/4-\delta)n)$ at every endpoint.
- **Exact failure.** The lattice has an exact $1/4$ limsup ceiling, while a uniform pointwise construction below that ceiling is unavailable.
- **Disposition.** Retained as a structural obstruction; a limsup bound is not a pointwise theorem.

## DE-020. Smooth CRT representative without the bridge factor

- **Claim tested.** Replace the true CRT target by $L_n=L_{\lfloor n/3\rfloor}Q_n$ and isolate a smooth representative.
- **Exact failure.** At $n=100$, the bridge factor is $D_{100}=42$; the true factorization is $L_n=M_nQ_n$ with $M_n=L_{\lfloor n/3\rfloor}D_n$ and $\log D_n=O(\sqrt n)$. Fake smooth residues $540$ ($n=20$) and $91875$ ($n=30$) show that smoothness alone does not encode the exact valuation signature $v_r(M_n)=\lfloor\log_r n\rfloor$.
- **Disposition.** Bridge-free route closed. Any continuation must preserve the exact prime-power valuation signature of $M_n$.

## DE-021. Bidirectional $k=3$ lock

- **Claim tested.** Use a reverse $k=3$ block identity to add an independent congruence to the forward highest-power condition.
- **Exact failure.** Reduction modulo a low highest-power prime reproduces the existing local test and fails to distinguish the true residue system from free passing labels $u_p=M_n\bmod p$.
- **Disposition.** Stopped; contributes no independent invariant.

## DE-022. $H_n^{(2)}$ kernels, $0.63$ platform, and $R_{m,h}$ step-function equality

- **Claim tested.** Corrected second-order harmonic kernels $R_{m,h}$ should achieve a sub-$0.50$ height exponent via a universal ratio-only step function $c_n(p)=c_0(p/n)$.
- **Exact failure.** With strict top-band gcd retention, audited A1/A2 exponents stay in $0.627$–$0.750$. At $n=168$ and $p\in\{97,107\}$, the exact valuation triple is $(3,3,4)$, giving $c_{168}(p)=3>2$ and refuting a universal ratio-only step equality (`scripts/verify_R_mh_step_function.py`).
- **Disposition.** One-dimensional/two-row kernel scans stopped at the $0.63$ platform.

## DE-023. Multi-kernel HNF lattice collapse

- **Claim tested.** Combine hundreds of top-valid odd double-pole kernels into a $2\times r$ matrix and extract a sub-half non-diagonal short vector via Hermite Normal Form (HNF).
- **Exact failure.** Exact integer HNF audits (`scripts/verify_hnf_multikernel.py`) prove $\det(H_n)=P_n$ identically, so the generated lattice collapses to the full CRT congruence lattice $\Lambda_n=\{(u,v):v\equiv uY_n\pmod{P_n}\}$. Under a hypothetical exception $Y_n\equiv 1\pmod{P_n}$, the short column collapses to the diagonal $(1,1)$.
- **Disposition.** Retained as an exact finite diagnostic; further naive kernel combinations cannot beat the unrestricted CRT lattice.

## DE-024. Fourth-order and conditional routes (Vojta / GRH / ERH / Schanuel)

- **Claim tested.** Close the moving-target height gap via fourth-order harmonic kernels or standard conjectures.
- **Exact failure.** Fourth-order kernels provide no certified $p$-adic gain; Vojta, GRH, ERH, and Schanuel remain conditional and do not supply a fixed-divisor, fixed-dimension contradiction for moving CRT labels.
- **Disposition.** Separated cleanly from all unconditional claims.

## Criterion for a future breakthrough

Any new mechanism must distinguish the true LCM residue object $M_n=L_n/Q_n$ (or the moving signed-cyclic reciprocal sum $M_n\sum_{p\in T_n}\varepsilon_p/p$) from artificial passing CRT labels while preserving the exact prime-power valuation signature, or establish a deterministic rough signed-reciprocal anti-concentration bound of the form $\|M_n\sum_{p\in T_n}\varepsilon_p/p\|\gg\exp(-(1/2-\delta)n)$.
