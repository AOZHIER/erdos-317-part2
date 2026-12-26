# Corrected (M_n) CRT interface

## Core proposition

Let $n\ge 10$, $m=\lfloor n/3\rfloor$,

\[
Q_n=\prod_{m<p\le n}p,
\qquad M_n=\frac{L_n}{Q_n},
\qquad D_n=\frac{M_n}{L_m}.
\]

Then

\[
L_n=L_mD_nQ_n,
\qquad
D_n=\prod_{p\le m}p^{\Delta_p},
\qquad
\Delta_p=\lfloor\log_p n\rfloor-\lfloor\log_p m\rfloor.
\tag{1}
\]

For $n\ge 10$, every $p>m$ satisfies $p^2>n$. Therefore $Q_n$ removes exactly the first power of each prime in $(m,n]$, and all remaining prime factors of $M_n$ are at most $m$. In particular,

\[
v_r(M_n)=\lfloor\log_r n\rfloor\quad(r\le m),
\qquad
v_r(M_n)=0\quad(r>m).
\tag{2}
\]

The bridge factor has the exact prime-power description

\[
\log D_n
 =\sum_{\substack{p\le m,\ a\ge2\\m<p^a\le n}}\log p.
\tag{3}
\]

Consequently,

\[
\log D_n
 =\sum_{a\ge2}\bigl(\vartheta(n^{1/a})-\vartheta(m^{1/a})\bigr)
 =O(\sqrt n),
\tag{4}
\]

where the last estimate uses the elementary Chebyshev bound
\(\vartheta(x)=O(x)\) and the fact that
\(\sum_{a\ge2}n^{1/a}=O(\sqrt n)\).

and hence

\[
\log M_n=\log L_m+o(n)\sim n/3,
\qquad
\log Q_n=\vartheta(n)-\vartheta(m)\sim 2n/3.
\tag{5}
\]

Thus $M_n<Q_n$ for all sufficiently large $n$. The exact representative forced by the front-band CRT is $M_n$, not $L_m$.

## Proof of the corrected CRT statement

Assume

\[
\sum_{k=1}^n\delta_k\frac{L_n}{k}=t,
\qquad
t\in\{-1,1\}.
\tag{6}
\]

For every prime $p\in(m,n]$, put $c_p=L_n/p$. Reducing (6) modulo $p$, all terms with $p\nmid k$ vanish. Since $p>n/3$, the only possible multiples are $p$ and $2p$. Hence

\[
t\equiv c_p\sum_{1\le j\le n/p}\frac{\delta_{jp}}j\pmod p.
\tag{7}
\]

For $p>n/2$, this gives $t\equiv c_p\delta_p\pmod p$, so $\delta_p=\pm1$ and $c_p\equiv\pm1\pmod p$. For $m<p\le n/2$, put $\eta_p=2\delta_p+\delta_{2p}$. Then

\[
t\equiv c_p\eta_p/2\pmod p,
\qquad
\eta_p\in\{-3,-2,-1,1,2,3\}.
\tag{8}
\]

Since $L_n=M_nQ_n$,

\[
M_n\equiv c_p(Q_n/p)^{-1}\pmod p
\qquad(p\mid Q_n).
\tag{9}
\]

Equations (8)--(9) put $M_n$ in a restricted CRT class modulo $Q_n$. By (5), once $n$ is large enough, $M_n$ is exactly the unique positive representative below (Q_n) of that class. This is the corrected form of the proposed “minimal smooth representative” interface.

## The low block must be all (m)-smooth integers

The exact low block is

\[
\mathcal K_{n,m}=\{k\le n: \text{every prime divisor of }k\text{ is at most }m\}.
\tag{10}
\]

It is generally larger than $[1,m]$. For $n=100,m=33$, it contains $49,64,81,100$. Therefore a CRT identity that replaces the low contribution by

\[
\sum_{k\le m}\delta_kL_m/k
\]

is invalid. The correct contribution is a sum over $k\in\mathcal K_{n,m}$, with coefficient $M_n/k$. This is precisely where the earlier (A=L_m) argument first failed.

## Five-test audit

1. **Real LCM versus CRT simulation.** The object (M_n) carries the exact valuation signature (2). A free CRT residue does not automatically carry that signature.
2. **No $1/4$-height assumption.** The argument uses only the identity $M_n=L_n/Q_n$, the prime-power bridge bound, and (M_n<Q_n). It does not assert a uniform bound on $\mu_n$.
3. **No homogeneous-character shortcut.** The non-homogeneous residues in (9) remain tied to the actual $L_n$ through (2).
4. **No artificial labels.** The required candidate is the single integer $M_n$, not independently chosen residues (u_p).
5. **Small solutions preserved.** The interface is invoked only for $n\ge10$. The exact witnesses at $n=3,4$ remain untouched.

## Remaining unconditional gap

The corrected interface still does not prove that the restricted CRT class contains no integer with the exact valuation signature (2). The first missing theorem is therefore

\[
\text{for all sufficiently large platform endpoints }n,
\quad
\operatorname{CRT}_{Q_n}(\text{allowed residues})
\text{ contains no }M\text{ satisfying (2)}.
\]

Smoothness alone cannot replace (2). For example, finite restricted-CRT searches produce the smooth residues

\[
n=20:\quad 540=2^2\!\cdot3^3\!\cdot5,
\qquad M_{20}=720=2^4\!\cdot3^2\!\cdot5,
\]

and

\[
n=30:\quad 91875=3\!\cdot5^4\!\cdot7^2,
\qquad M_{30}=75600=2^4\!\cdot3^3\!\cdot5^2\!\cdot7.
\]

Both fake residues are $m$-smooth, but neither has the exact valuation signature of (M_n).

This is the precise target for the next attack. The previous target $A=L_m$ is withdrawn.
