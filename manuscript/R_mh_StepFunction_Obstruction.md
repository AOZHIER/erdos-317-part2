# (R_{m,h}) top-band step-function audit

## Scope

This note fixes

\[
 m=3n/7,\qquad h=n/7
\]
when (7\mid n), and uses the exact coefficients from `verify_R_mh_kernel.py`.
For a prime (p>n/2), put

\[
c_n(p)=\min\{v_p(Q),v_p(L_n^2I),v_p(L_n^2P)-1\}_+ .
\]

The last term is the mandatory top-band retention cap.  Thus (c_n(p)) is
the exact exponent of (p) in the largest admissible common factor for this
kernel, after the top-band congruence is preserved.

## Exact finite computation

For every audited (n), the script computes (A_a,B_a,Q,P,I) as `Fraction`
values and then computes (c_n(p)) by repeated integer division.  It also
checks the positive controls

\[
6/1-6/2=3,
\qquad -12+6+4+3=1
\]

coming from (n=3,4), so this asymptotic kernel audit does not remove the
known genuine solutions.

The output is reproduced below.

```
n=70  TOP_TABLE=37:2,41:2,43:2,47:2,53:1,59:1,61:1,67:1
n=105 TOP_TABLE=53:2,59:2,61:2,67:2,71:2,73:2,79:1,83:1,89:1,97:1,101:1,103:1
n=140 TOP_TABLE=71:2,73:2,79:2,83:2,89:2,97:2,101:1,103:1,107:1,109:1,113:1,127:1,131:1,137:1,139:1
n=168 TOP_TABLE=89:2,97:3,101:2,103:2,107:3,109:2,113:2,127:1,131:1,137:1,139:1,149:1,151:1,157:1,163:1,167:1
n=175 TOP_TABLE=89:2,97:2,101:2,103:2,107:2,109:2,113:2,127:1,131:1,137:1,139:1,149:1,151:1,157:1,163:1,167:1,173:1
n=210 TOP_TABLE=107:2,109:2,113:2,127:2,131:2,137:2,139:2,149:2,151:1,157:1,163:1,167:1,173:1,179:1,181:1,191:1,193:1,197:1,199:1
```

For (n=70,105,140,175,210), the generic interval pattern is exactly

\[
c_0(p)=
 \begin{cases}
 2,&n/2<p\le 5n/7,\\
 1,&5n/7<p\le n.
 \end{cases}
\tag{1}
\]

The exact case (n=168) gives

\[
c_{168}(97)=c_{168}(107)=3,
\]

while both primes lie in the first interval of (1).  These are upward spikes, with $c_n(p)=3>2$.  They disprove the exact equality $c_n(p)=c_0(p/n)$, while leaving the one-sided lower bound $c_n(p)\ge c_0(p/n)$ intact.  Their complete exact
valuation triples are

\[
(v_p(Q),v_p(L_n^2I),v_p(L_n^2P))=(3,3,4),
\]

so the spike is not a numerical rounding issue.  It comes from an additional
mod-(p) cancellation in the integer sums defining (Q) and (L_n^2I).

## What can and cannot be stated as a theorem

The finite identity

\[
c_n(p)=\min\{v_p(Q),v_p(L_n^2I),v_p(L_n^2P)-1\}_+
\]

is unconditional.  The interval rule (1) is only a generic observed pattern,
not an exact step-function theorem.  The (n=168), (p=97,107) spike is the
first explicit failure of the proposed universal rule.  Therefore a claimed
periodic function depending only on $p/n$ (or only on $\tau=n/p$) is false
without an additional residue-class/cancellation state.

If one *assumes* (1) outside a zero-density exceptional set, its top-band
contribution, using the prime number theorem, would be

\[
\int_{1}^{7/5}\frac{d\tau}{\tau^2}
 +2\int_{7/5}^{2}\frac{d\tau}{\tau^2}
 =\frac57,
\]

where $\tau=n/p$.  This is only a top-band heuristic.  The low bands and
the exceptional cancellation states are still needed to determine

\[
\gamma(3/7,1/7)=\lim_{n\to\infty}n^{-1}\log G_{\max}.
\]

No uniform lower or upper bound for that full (gamma) follows from (1).
In particular, the data do not certify (E<0.50), and they also do not prove
that the limiting (E_*) is strictly larger than (0.50).

## First failed step in the proposed proof

The first invalid implication is

\[
\text{Lucas block congruences for }A_a,B_a
\Longrightarrow
c_n(p)=c_0(p/n)\text{ for every top-band }p.
\]

Lucas congruences control each summand, but the valuation of their *sum* can
increase when the residue-level leading terms cancel.  The two (n=168)
spikes exhibit exactly this phenomenon.  Any valid periodic theorem must add a
finite-state residue variable recording those cancellations, and then prove
that the state distribution has a controlled density.  That result is not
currently available.

## Reproducibility

Run

```sh
python -B scripts/verify_R_mh_step_function.py
```

The script uses only integer arithmetic and `Fraction` for the core checks,
keeps the (n=3,4) controls, and reports the exact spike as
`FINITE_STEP_RULE=REFUTED_BY_EXACT_SPIKE`.
