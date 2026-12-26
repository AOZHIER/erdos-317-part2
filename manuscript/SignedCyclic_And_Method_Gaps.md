# Literature and method synthesis for Erdős #317 Part 2

Date: 2026-12-26. This is a transfer audit and a proposed target theorem. It does not claim a solution.

## Executive decision

The broad search still points to a **method gap first** and a **construction gap second**. The strongest new finite experiment, the multi-kernel HNF scan, is an exact diagnostic but collapses to the full CRT lattice. It does not survive the hypothetical exceptional congruence (Y_n\equiv1\pmod{P_n}). The most useful new algebraic interface is a signed cyclic-system identity, which converts the top-band equations to one integer reciprocal relation. Existing Giuga and cyclic-system theorems do not have the required moving-(M_n), mixed-sign quantifiers.

## 1. Exact signed cyclic reduction

Let
\[
T_n=\{p:n/2<p\le n\},\quad P=\prod_{p\in T_n}p,\quad M=L_n/P.
\]
Assume the top-band conditions
\[
M(P/p)\equiv\varepsilon_p\pmod p,
\qquad \varepsilon_p\in\{\pm1\}.
\tag{1}
\]
Set (q_p=\varepsilon_p p) and (E=\prod_{p\in T_n}\varepsilon_p). Then
\[
\prod_{r\ne p}q_r=E\varepsilon_p(P/p),
\]
so (1) is equivalent to the signed cyclic system
\[
M\prod_{r\ne p}q_r\equiv E\pmod{|q_p|}
\qquad(p\in T_n).
\tag{2}
\]
The (q_p) are pairwise coprime and ((M,E)=1). Summing the congruences after clearing denominators gives the exact integer identity
\[
M\sum_{p\in T_n}\frac{\varepsilon_p}{p}-\frac{E}{P}=k,
\qquad k\in\mathbb Z.
\tag{3}
\]
Indeed, the numerator (M\sum_p P\varepsilon_p/p-E) is divisible by every (p\mid P), hence by (P). Moreover
\[
M\sum_p \varepsilon_p(P/p)-E=kP,
\tag{4}
\]
so reducing modulo every prime dividing (M) gives ((k,M)=1). Equivalently, with
\[
s_\varepsilon=\sum_{p\in T_n}\varepsilon_p(P/p),
\]
we have the single scalar CRT equation
\[
M s_\varepsilon\equiv1\pmod P.
\tag{5}
\]
This is an exact reformulation, not a probabilistic model.

A useful anti-concentration formulation is therefore
\[
\left\|M\sum_{p\in T_n}\frac{\varepsilon_p}{p}\right\|
\gg \exp(-(1/2-\delta)n)
\tag{6}
\]
for the signs forced by the LCM residue, with some fixed (delta>0). The exceptional system would force the left side to equal (1/P=\exp(-(1/2+o(1))n)). Proving (6) uniformly is a concrete cross-prime theorem target.

## 2. Why Lagarias/Giuga tools do not close the gap

Lagarias, *Cyclic systems of simultaneous congruences*, arXiv:0712.3954, proves the correspondence between (2) and (3), and gives finiteness and double-exponential bounds for signed systems when the coefficient (r\ge2). Here (r=M\sim\exp(n/3)), while the number of moduli is (π(n)-π(n/2)\sim n/(2\log n)). The published recursive bound is vastly larger than the ambient prime scale (n), so it gives no contradiction.

Grau--Sánchez Galán, arXiv:2612.08266, proves strong counting bounds for uniform-sign Giuga systems and nonzero fixed residues. Our signs vary with (p), and the cofactor (M) is an endpoint-dependent smooth integer. The uniform-sign theorem therefore does not transfer.

The exact identity does yield two necessary facts that should be retained. First, (k=0) is impossible because (4) would give (M s_\varepsilon=E) with (M>1). Second, (k) is coprime to every prime (le n/3) dividing (M). Neither fact controls the size or residue distribution of (k).

## 3. Smooth-number, inverse-sieve, and Hilbert-cube literature

At the corrected low scale, (M=L_{\lfloor n/3\rfloor}D_n) with (log D_n=O(\sqrt n)), so the smoothness parameter is (y\asymp\log X) for (X\asymp M), while the deterministic modulus has (log P\sim n/2). Harper/Soundararajan, Drappeau--Granville--Shao, Hardy--Xu, and Yang require (y\ge(\log X)^C) for a fixed (C>1), or average over moduli. They do not reach (y\sim\log X) with a prescribed product of (\asymp n/\log n) primes and two-point local classes.

Croot--Mao--Pohoata--Yip, arXiv:2607.15311, reaches the critical prime cutoff (p\asymp\log N) for a quadratic inverse theorem, but its density hypothesis fails for the raw signed CRT set: (2^{|T_n|}=\exp(O(n/\log n))\ll\sqrt P=\exp((1/4+o(1))n)). Periodic thickening meets the density threshold only by adding a height range of order (P), which loses the desired bound and forgets the exact LCM valuation signature.

Croot--Mao--Yip, arXiv:2603.14654, gives inverse structure for Hilbert cubes in smooth numbers. Our restricted CRT candidate set is not an additive cube and does not supply the required subset-sum closure. The result is a structural guide, not a transfer theorem.

## 4. Multi-kernel HNF experiment and its exact limitation

The committed script `research/verify_hnf_multikernel.py` uses only `Fraction` and exact integer HNF. For (n=60,90,120,150) it found respectively 747, 789, 659, and 828 top-valid generators. The HNF columns are
\[
(P_n,0),\qquad(d_n,1),
\]
with
\[
\log d_n/n=0.397624,\ 0.434990,\ 0.481704,\ 0.432570.
\]
Every generator and every HNF column passes (p\mid(uY_n-v)) for all top-band (p).

The determinant is exactly (P_n), so the generated lattice equals the full congruence lattice
\[
\Lambda_n=\{(u,v):v-uY_n\equiv0\pmod{P_n}\}.
\]
Thus (d_n) is only the canonical inverse representative (Y_n^{-1}\pmod{P_n}). Under the hypothetical exception (Y_n\equiv1\pmod{P_n}), the short column becomes ((1,1)), the diagonal vector. Therefore these finite low values cannot prove strictness. Direct inverse diagnostics through (n=2000) also reach (0.49903) at (n=1500), so no stable sub-half margin is visible for the unrestricted inverse.

## 5. Construction literature

Prellberg, arXiv:2609.06895, gives a credible Rhin--Viola/Viola--Zudilin mechanism: two factorial expansions of the **same coefficient vector** permit cell-by-cell choice of the lower p-adic cost. Brown, arXiv:2604.20741, gives a determinant-level transfinite-diameter template. Neither paper treats a moving (P_n), the strict reserve (v_p(w)\ge v_p(G)+1), or the singleton local density (2/p). Linear combinations of unrelated audited kernels were tested and did not improve the exponent. A genuine same-vector dual expansion remains the only construction route that is not a reparametrization.

Hu, arXiv:2608.01781, and earlier factorial value-set papers improve value-set size for a fixed prime. They do not control the anti-diagonal family ((p,n-p)) with a common endpoint target.

## 6. Next theorem worth proving

The highest-value target is a deterministic **rough signed-reciprocal anti-concentration theorem**. One possible formulation is: for every platform endpoint and the signs forced by (1),
\[
\left|M\sum_{p\in T_n}\frac{\varepsilon_p}{p}-k\right|\ge \exp(-(1/2-\delta)n)
\quad\text{for every }k\in\mathbb Z,
\]
for some fixed (delta>0). The exceptional system forces equality to (1/P=\exp(-(1/2+o(1))n)), so such a theorem would immediately exclude it.

This target must use the actual LCM residue vector, not free labels. A proof based only on local two-point projections or periodic thickening is insufficient, as shown by the HNF and inverse-sieve audits.

## 7. Final route decision

* **Unconditional and useful:** signed cyclic identity (3)--(5), exact HNF finite audit, corrected (M_n) valuation interface.
* **Finite only:** all HNF exponents and inverse diagnostics.
* **Method missing:** deterministic many-modulus anti-concentration at (y\sim\log X), or a partial-Giuga theorem with mixed signs and an external-prime cutoff.
* **Construction missing:** a same-coefficient-vector Rhin--Viola dual expansion with a strict top-band reserve.

No currently located paper supplies either missing theorem. Further two-parameter kernel scans should stop. The next productive experiment is to derive and test a mixed-sign reciprocal anti-concentration bound, while keeping the dual-expansion construction as the only serious alternative.
