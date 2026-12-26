# Closure of the linear-form, reciprocity, and five-band audit

This note is the paper-level closure of the two gaps marked in
`FiveBand_Proof_Audit.md`.  It records the exact local algebra, the uniform
Stirling calculation for the parameter set `(A,M,B)=(19,56,130)`, and the
boundary between proved statements and inputs.  It does **not** claim a proof
of the original Erdős #317 Part 2 assertion for all sufficiently large `n`.

## 1. Linear forms and notation

Put

\[
 R_h(t)=\frac{n!}{h!g!}
 \frac{\prod_{a=1}^{h}(t-a)}
 {\prod_{i=0}^{m}(t+i)(t+n-i)},\qquad g=n-2m-1,
\]

and let `C_i` be the residue at `t=-i`:

\[
 C_i=(-1)^{i+h}\binom ni\binom{i+h}{h}
       \binom{n-m-1-i}{g}.
\]

For `d=0,1`, define

\[
 q_d=\sum_{i=0}^{m}(-i)^d C_i,
 \qquad Z_d=L_n I(t^dR_h),
 \qquad L_n=\operatorname{lcm}(1,\ldots,n).
\]

The partial-fraction identity gives

\[
 Z_d=-\sum_i(-i)^d C_i L_nH_i,
\]

where the right-hand sum includes both pole blocks.  All statements below are
about these integer linear forms.  A hat means division by the common factor
`G` selected by the A/B local valuation rules in `E317_Mixed_20261223.md` §4.

## 2. Top-band quadratic divisibility after common cancellation

Let `p` be a top-band prime, `n/2<p\le n`, and assume `p\mid G`.  Write

\[
 X=L_nH_n,\qquad I_d=I(t^dR_h),\qquad
 P_d=q_dH_n-I_d.
\]

Then

\[
 Z_d-(L_n/p)q_d=q_d(X-L_n/p)-L_nP_d. \tag{2.1}
\]

The first term in (2.1) is divisible by `p^2`.  Indeed `p\mid q_d` by the
definition of `G`, and

\[
 X-L_n/p=L_n\sum_{1\le j\le n,\ j\ne p}\frac1j
\]

is divisible by `p`, since every denominator in the sum is prime to `p` and
`L_n` contains one factor `p` (there is no `p^2` in `L_n` for a top-band
prime).

It remains to prove `p\mid P_d`.  Set `n=p+v`, `0\le v<p`, and write
`c_j=(-j)^dC_j`.  The two pole blocks give the exact decomposition

\[
 P_d=\sum_{j\le m}c_jH_j
      +\sum_{j\ge n-m}c_j(H_j-H_n). \tag{2.2}
\]

The following term-by-term valuation check is the point that was implicit in
the earlier audit.

* If `v<j<p`, Legendre's formula gives
  \[
  v_p\!\binom nj=1,
  \]
  because `v_p(n!)=1`, while `j!` and `(n-j)!` contain no factor `p`.
  Hence `c_j\equiv0\pmod p` for these terms.
* If `v<j<p` and `j+h\ge p`, then
  \[
  v_p\!\binom{j+h}{h}=1,
  \]
  because `j+h<2p`, `j<p`, and `h<p`.  Thus every term in the right block
  with `n-m\le j<p` contains **two explicit factors of `p`**, one from
  `\binom nj` and one from `\binom{j+h}{h}`.  Since `j<p`, its harmonic
  denominator is a `p`-unit.  These terms are therefore individually
  divisible by `p^2` before summation.  This is the required right-block
  check, and it remains valid when `p\mid h!` because the displayed binomial
  valuation already includes the denominator valuation.
* For the remaining right-block terms write `j=p+y`, `0\le y\le v`.  Lucas'
  theorem, including the sign from `(-j)^d`, gives
  \[
  c_{p+y}\equiv-c_y\pmod p. \tag{2.3}
  \]
  If `v>m`, append the zero coefficients `c_{m+1},\ldots,c_v` to the left
  block.  The harmonic congruence
  \[
  H_{p+y}-H_n\equiv H_y-H_v\pmod p
  \]
  follows by pairing the terms `p+r` with `r`.  Substitution of (2.3) into
  (2.2), after the individually `p^2`-divisible terms have been removed,
  leaves
  \[
  P_d\equiv H_v\sum_{j=0}^{m}c_j=H_vq_d\equiv0\pmod p. \tag{2.4}
  \]

Equations (2.1)--(2.4) prove

\[
 p^2\mid Z_d-(L_n/p)q_d,
 \qquad d=0,1. \tag{2.5}
\]

Consequently the top-band congruence survives cancellation:

\[
 \widehat Z_d\equiv(L_n/p)\widehat q_d\pmod p.
\]

The proof uses one factor of `p` from `q_d`, one from `X-L_n/p`, and the two
factors in each right-block summand of (2.2).  It never replaces `p` by a
prime power.

## 3. The five-band closure

For the parameter family
\[
 n=Bk+r,\quad m=Mk,\quad h=Ak,
 \qquad (A,M,B)=(19,56,130),
\]
the local residue calculation gives the following exact coefficients after
division by `G`:

\[
\begin{array}{c|c|c}
\text{band}&\text{prime range}&\lambda_j\\ \hline
1& n/2<p\le n&1\\
2& m<p\le n/2&1/2\\
3& n/4<p\le n/3&-1/6\\
4& n/5<p\le m/2&1/12\\
5& (n-m+h)/4<p\le n/5&1/30.
\end{array}
\]

For every prime in the indicated range and `d=0,1`,

\[
 \widehat Z_d\equiv (L_n/p)\lambda_j\widehat q_d\pmod p. \tag{3.1}
\]

The first row is (2.5).  In the second row, `p` divides every un-hatted
coefficient in the lifted Lucas block and the first nonzero quotient is the
second finite-difference block, giving the factor `1/2`.  The third through
fifth rows have no common factor at that prime.  Their complete finite sums
are

\[
 -\sum_{s=0}^{j}(-1)^s\binom jsH_s=\frac1j,
 \qquad
 \sum_{s=0}^{b}(-1)^s\binom js=(-1)^b\binom{j-1}{b},
\]

so `\lambda_3=-1/6`, `\lambda_4=1/12`, and `\lambda_5=1/30`.

The finite certificate `verify_param_130.py` checks (3.1), divisibility by
`G`, and all 260 cases `k=19,20`, `0\le r<130`.  This is a Tier 2 finite
certificate.  The all-`k` assertion in (3.1) is the paper-level Lucas lemma
whose boundary conditions are stated in `FiveBand_Proof_Audit.md`.

## 4. Uniform height calculation

For `f(x)=x\log x` and `f(0)=0`, define

\[
\begin{aligned}
 U(x)&=f(B)-f(A)-f(B-2M)+2f(x)+f(x+B-M)\\
 &\quad-f(x-A)-f(x+M)-f(x+B),\\
 V(y)&=f(A)+f(B)-2f(y)-f(A-y)-f(B-y)\\
 &\quad+f(2M-y)-f(M)-f(M-y).
\end{aligned}
\]

Let `\alpha=B^{-1}\max_{x\ge A}U(x)` and
`\beta=B^{-1}\max_{0\le y\le A}V(y)`.  Differentiation gives

\[
 U'(x)=\log\frac{x^2(x+B-M)}{(x-A)(x+M)(x+B)},
\]
\[
 V'(y)=\log\frac{(A-y)(B-y)(M-y)}{y^2(2M-y)}.
\]

The numerator-minus-denominator in each ratio is strictly decreasing after its
single positive crossing.  Thus each maximum is bracketed by rational
bisection using integer products only.

Robbins' expansion is used in the form

\[
 \log N!=\left(N+\tfrac12\right)\log N-N+\tfrac12\log(2\pi)+\rho_N,
\]
\[
 \frac1{12N}-\frac1{360N^3}<\rho_N<
 \frac1{12N}-\frac1{360N^3}+\frac1{1260N^5}. \tag{4.1}
\]

When the factorials in `Z_d` and `q_d` are substituted, the `\log(2\pi)`
terms cancel.  The remaining errors are uniform in `0\le r<B`: the Robbins
terms contribute `O(1/k)`, the finite prefactors contribute `O(\log k)`, and
the geometric tail of the positive summation contributes `O(\log k)`.  After
division by `n=Bk+r`, these are `o(1)` uniformly in the residue.

The common-factor step function contributes
\[
 \log G=(\gamma+o(1))n,
 \qquad
 \gamma\in[0.46467230,0.46467310]. \tag{4.2}
\]
The interval in (4.2) is the explicit rational output of the independent
step-function audit.  The new certificate does not silently re-prove (4.2).
It verifies that, conditional on (4.2), the entropy maxima imply

\[
\begin{aligned}
 \log|\widehat Z_d|&\le(0.47694550+o(1))n,\\
 \log|\widehat q_d|&\le(0.47661553+o(1))n.
\end{aligned} \tag{4.3}
\]

More precisely, the all-rational interval computation returns the strict upper
prefixes

\[
 1+\alpha-\gamma<0.476945492405,
 \qquad
 \beta-\gamma<0.476615523295.
\]

Run `verify_closure_constants.py` to reproduce these inequalities.  Its
`atanh` series, root brackets, Robbins corrections, and comparisons use only
`Fraction`; no floating-point value is trusted.

## 5. Consequence for the closed single-endpoint obstruction

Suppose the five-band lemma (3.1), the height estimate (4.3), and the
non-vanishing determinant are all available for a given large `n`.  For a
top-band sign `\sigma\in\{-1,+1\}`, let

\[
 U_\sigma=\sum_{\substack{n/2<p\le n\\\delta_p=\sigma}}\log p,
 \qquad
 V_\sigma=\text{the matched weight from bands 2--5}.
\]

The product of primes for which
`\widehat Z_d-\sigma\widehat q_d\equiv0\pmod p` divides a nonzero linear
combination of the two hatted rows.  Therefore

\[
 U_\sigma+V_\sigma
 \le (0.47694550+o(1))n.
\]

Since `U_++U_-=(1/2+o(1))n`, we obtain, for either sign,

\[
 U_{-\sigma}>0.02305n+V_\sigma
 \tag{5.1}
\]

for all sufficiently large `n`, with the `o(n)` made uniform by (4.1)--(4.2).

This applies immediately to the special subset form

\[
 1-\sum_{k\in A}\frac1k=\frac{\varepsilon}{L_n},
 \qquad \varepsilon\in\{-1,+1\}.
\]

For `p>n/2`, clearing denominators leaves only the `k=p` term.  Hence every
top-band coefficient has the same sign (after a global sign change if
necessary), so one of `U_+`,`U_-` is zero.  This contradicts (5.1), provided
the five-band and height inputs are in force.  The conclusion is a conditional
special-subset obstruction, not a solution of the general three-value problem.

## 6. Independent audits of the other unconditional chains

The five-record argument in `Records.md` is an unconditional statement about
the monotone function `f(n)`.  Its paper-level conclusions are

* every sufficiently large `[X,1.26X]` contains `n` with
  `B(n)>\exp((0.1301-o(1))n)`,
* an equality endpoint is followed by a strict drop no earlier than
  `(8/7-o(1))n`, and
* the first equality point on a plateau satisfies
  `f(n-1)\ge\exp(-(5/6+o(1))n)`.

The derivation uses exact prime-power divisibility and five records.  It does
not infer finiteness of equality points, because a long constant plateau is
allowed.

The reciprocity audit is also unconditional at its algebraic level.  For the
top-band sign graph, Gallai's even-degree argument gives the non-homogeneous
system `M_Ux=b_U` and hence a decomposition

\[
 \eta_n(p)=\chi_A(p)+\chi_B(p)
\]

on the tested primes.  The homogeneous comparison `M_Ux=0` instead gives
`\chi_A(p)+\chi_B(p)=+1`; therefore a rank bound alone cannot determine the
sign of the true non-homogeneous solution.  The Heath--Brown binary-rank lower
bound `\rho_n\gg_\varepsilon n^{1/2-\varepsilon}\log n` is a structural
obstruction, not a positivity theorem.  GRH/RH explicit-formula statements in
`E317_Reciprocity_20261223.md` §4 remain conditional and are excluded from the
unconditional theorem list.

## 7. Evidence-level ledger

| item | level | status |
|---|---|---|
| top-band `p^2` divisibility (2.5) | Tier 1 algebra | closed above, with right-block Legendre valuations |
| five-band coefficients and finite parameter cases | Tier 2 / paper lemma | 260 exact finite cases pass; all-`k` statement uses the stated Lucas lemma |
| Robbins entropy bounds | Tier 2 rational interval | `verify_closure_constants.py` passes |
| common-factor interval (4.2) | Tier 2 input | quoted from the independent step-function audit |
| five-record short-interval theorem | Tier 1 paper proof | unconditional, does not imply finiteness |
| Gallai decomposition and rank obstruction | Tier 1 structural proof | unconditional; sign positivity is open |
| GRH/RH explicit-formula consequences | Conditional | not used in the unconditional claims |

The honest release statement is therefore a rigorous closure of the local
linear-form and reciprocity interfaces, together with a certified height
calculation conditional on the explicitly identified common-factor limit.  It
does not advertise Erdős #317 Part 2 as solved.
