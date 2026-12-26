# Self-Contained Closure of the Linear-Form, Five-Band, Lattice, and Reciprocity Proofs

This note gives a **fully self-contained, step-by-step derivation** of:
1. the two-row linear-form matrix $M_h$ and its exact non-vanishing determinant formula;
2. the A/B local $p$-adic valuation rules and the step-function integral for the common-factor exponent $\gamma$;
3. the top-band $p^2$ divisibility closure after admissible cancellation and the complete five-band congruence proof ($\lambda_1=1,\ \lambda_2=1/2,\ \lambda_3=-1/6,\ \lambda_4=1/12,\ \lambda_5=1/30$);
4. the uniform Robbins height calculation for $(A,M,B)=(19,56,130)$ and its single-endpoint consequence;
5. the unconditional $1/4$ uniform top-band lattice height barrier ($\limsup (\log \mu_n)/n = 1/4$); and
6. the Gallai non-homogeneous two-character decomposition and Heath-Brown binary-rank lower bound.

All finite identities, determinant fixtures, rational interval bounds for $\gamma$, and reciprocity controls are reproduced independently by `scripts/verify_e317_mixed.py`, `scripts/verify_closure_constants.py`, `scripts/verify_param_130.py`, `scripts/verify_closure_main_theorems.py`, and `scripts/verify_e317_reciprocity.py`. **This note does NOT claim a full resolution of Erdős–Graham Problem #317 Part 2 for all sufficiently large $n$.**

---

## 1. Linear Forms and Exact Determinant Formula

Let $1 \le m$, $2m+1 \le n$, $g = n - 2m - 1$, and $0 \le h \le 2m - 1$. Following the rational linear-form construction in the Rhin–Viola / Hata tradition [Hata 1993; Rhin–Viola 1996, 2001], define
$$
R_h(t) = \frac{n!}{h!\,g!}\frac{\prod_{a=1}^{h}(t-a)}{\prod_{i=0}^{m}(t+i)(t+n-i)}.
$$
The residue of $R_h(t)$ at $t = -i$ ($0 \le i \le m$ or $n-m \le i \le n$) is
$$
C_i = (-1)^{i+h}\binom{n}{i}\binom{i+h}{h}\binom{n-m-1-i}{g},
$$
where generalized binomial coefficients $\binom{x}{g} = x(x-1)\cdots(x-g+1)/g!$ are used for negative upper arguments $x < 0$. Define the left-block moments and scaled sums
$$
q_d = Q(t^d R_h) = \sum_{i=0}^{m}(-i)^d C_i, \qquad
I(t^d R_h) = \sum_{k=1}^{\infty} k^d R_h(k), \qquad
Z_d = L_n I(t^d R_h) \qquad (d = 0,1),
$$
where $L_n = \operatorname{lcm}(1,\ldots,n)$ and $M_h = \begin{pmatrix} q_0 & Z_0 \\ q_1 & Z_1 \end{pmatrix}$. Since $t^d R_h(t) = O(t^{d+h-2m-2}) = O(t^{-2})$ as $|t| \to \infty$ for $d \in \{0,1\}$ and $h \le 2m-1$, partial fractions and the harmonic-number telescoping identity $\sum_{k=1}^\infty (\frac{1}{k} - \frac{1}{k+i}) = H_i$ yield
$$
Z_d = -\sum_{i \in [0,m] \cup [n-m,n]} (-i)^d C_i L_n H_i \in \mathbb{Z},
$$
so $M_h \in \mathbb{Z}^{2\times 2}$.

**Proposition 1.1 (Exact Determinant Identity).** *For all integers $1 \le m$, $2m+1 \le n$, $g = n-2m-1$, and $0 \le h \le 2m-1$,*
$$
\det M_h = (-1)^{m+h} L_n \frac{(2m-h-1)!\,(n-m+h)!}{(m!)^3\, g!} \ne 0. \tag{1.1}
$$

*Proof.* For $0 \le h \le 2m-2$, set $S(t) = (t-h-1)(t+m)(t+n)R_h(t)$. Direct algebraic simplification gives
$$
S(t+1) - S(t) = R_h(t)\bigl(-d t^2 + e t + f\bigr),
$$
with $d = 2m - h - 1 > 0$, $e = (h+1)(m+n) - mn$, and $f = mn(h+1)$. Since $S(1) = 0$ and $S(t) \to 0$ as $t \to \infty$, telescoping gives $I(S(t+1)-S(t)) = 0$. Moreover $S(t)$ has no poles at $t=1$ or $t=-m$, so the sum of residues of $S(t+1)-S(t)$ on $\{-m,\ldots,0\}$ vanishes. Using $(t-h-1)R_h(t) = (h+1)R_{h+1}(t)$ and solving for the $(h+1)$-st row pair in terms of the $h$-th yields the exact transition matrix
$$
M_{h+1} = \frac{1}{h+1}\begin{pmatrix} -(h+1) & 1 \\ f/d & e/d - (h+1) \end{pmatrix} M_h,
$$
whose determinant is $-(n-m+h+1)/(2m-h-1)$. For the base case $h=0$, put $S_0(t) = (t+m)(t+n)R_0(t)$; then $S_0(t+1)-S_0(t) = -m(2t+n)R_0(t)$, which gives
$$
2 q_1(R_0) + n q_0(R_0) = 0, \qquad
2 I(t R_0) + n I(R_0) = \frac{S_0(1)}{m} = \frac{(n-m)!}{m\,(m!)\,g!}.
$$
By the Chu–Vandermonde identity, $q_0(R_0) = (-1)^m \binom{2m}{m}$. Thus $\det M_0 = \frac{1}{2} L_n q_0(R_0) S_0(1)/m = (-1)^m L_n \frac{(2m-1)!(n-m)!}{(m!)^3 g!}$. Multiplying by the transition determinants for $0, 1, \ldots, h-1$ proves (1.1). $\square$

*(Verified symbolically and on 456 + 392 finite fixtures in `scripts/verify_e317_mixed.py`.)*

---

## 2. A/B Local Valuation Rules and Step-Function Derivation of $\gamma$

Fix integer ratios $(A,M,B)$ with $n = Bk + r$ ($0 \le r < B$), $m = Mk$, $h = Ak$, $g = n - 2m - 1$. For any prime $\sqrt{n} < p \le n$, let
$$
u = h \bmod p, \quad e = g \bmod p, \quad z = (n-m-1)\bmod p, \quad v = n \bmod p, \quad w = m \bmod p, \quad N = p - 1 - u.
$$
Define the local common-factor exponent $c_p \in \{0, 1, 2\}$ and $G = \prod_{\sqrt{n} < p \le n} p^{c_p}$ by:
- **Class A ($c_p = 1$):** $v > u + e + 1$, and ($z < e$ or $z \ge \min(v, N)$); if $p > n/2$, additionally require $p < 2m - h$ and $p \le n - m + h$.
- **Class B ($c_p \in \{1, 2\}$):** $p \le n/2$, $z < e$, and $z \ge \min(v, N)$ give $c_p = 1$; if in addition $z \ge \max(v, N)$ and $e - v < N$, set $c_p = 2$.
- Otherwise $c_p = 0$.

Notice Classes A and B are disjoint because $v > u + e + 1$ implies $\min(v, N) > e$.

**Proposition 2.1 (Divisibility by $G$).** *For every prime $\sqrt{n} < p \le n$ and $d \in \{0,1\}$, one has $p^{c_p} \mid q_d$ and $p^{c_p} \mid Z_d$.*

*Proof.* Write $i = b p + y$ ($0 \le y < p$) and apply Lucas' theorem to the three binomial factors in $C_i$ (using $(1+T)^p \equiv 1+T^p \pmod p$ in $\mathbb{F}_p[[T]]$ for negative upper arguments). A term is nonzero mod $p$ only if $y \le \min(v, N)$ and $(z - y) \bmod p \ge e$.
- *Class A:* Both subcases ($z \ge e \Rightarrow y \le z-e = w$; $z < e \Rightarrow z < y \le z+p-e = w$) keep the upper digit of the third binomial constant across the nonzero support and strictly preserve truncation at $i \le m$. Modulo $p$, each $b$-block sum is a constant multiple of
  $$
  \sum_{y=0}^{v} (-1)^y \binom{v}{y} \binom{u+y}{u} \binom{z-y}{e} (-y)^d.
  $$
  The polynomial $\binom{u+y}{u}\binom{z-y}{e}(-y)^d$ has degree $u + e + d \le u + e + 1 < v$, so its $v$-th finite difference vanishes identically. Hence $p \mid q_d$. Since $L_n H_{bp+y} \equiv (L_n/p) H_b \pmod p$ for $p > \sqrt{n}$, each $b$-block in $Z_d$ also vanishes mod $p$, giving $p \mid Z_d$.
- *Class B ($c_p \ge 1$):* Since $z < e$ and $z \ge \min(v, N)$, no $y \in [0, p-1]$ satisfies both $y \le \min(v, N)$ and $(z-y)\bmod p \ge e$; thus $p \mid C_i$ for every $i$, giving $p \mid q_d, Z_d$.
- *Class B ($c_p = 2$):* Under the extra hypotheses $z \ge \max(v, N)$ and $e - v < N$, terms with $y > z$ have two factors of $p$ (from $\binom{n}{i}$ and $\binom{i+h}{h}$), while terms with $y \le z$ have $p \mid \binom{n-m-1-i}{g}$. Expanding $(1+T)^p = 1 + T^p + p F(T)$ to first order gives, for $s < e$,
  $$
  p^{-1}\binom{Mp+s}{jp+e} \equiv M\binom{M-1}{j}\frac{(-1)^{e-1-s}s!(e-1-s)!}{e!} \pmod p.
  $$
  Setting $s = z - y$ and $d' = z - v = e - 1 - z$ (from $n = 2m + g + 1$ with $v \le z < e$), and using $\binom{u+y}{u} \equiv (-1)^y \binom{N}{y} \pmod p$, the block sum of $C_{bp+y}/p$ reduces modulo $p$ to a constant multiple of
  $$
  \sum_{y=0}^{N} (-1)^y \binom{N}{y} \binom{z-y}{d'}\binom{d'+y}{d'}(-y)^d.
  $$
  The polynomial degree is $2d' + d \le 2d' + 1 = e - v < N$ (and $v \le z < w$ ensures truncation at $m$ drops no nonzero term), so this $N$-th finite difference vanishes mod $p$. Hence $p^2 \mid q_d, Z_d$. $\square$

**Proposition 2.2 (Asymptotic Common-Factor Exponent $\gamma$).** *Set $t = \{k/p\}$ and let $c(t) \in \{0,1,2\}$ be the piecewise-constant function obtained by replacing $(u,e,z,v,N)/p$ in the A/B rules with $(\{At\}, \{(B-2M)t\}, \{(B-M)t\}, \{Bt\}, 1-\{At\})$ and strict inequalities. By the Prime Number Theorem [Rosser–Schoenfeld 1962],*
$$
\lim_{n\to\infty} \frac{\log G}{n} = \gamma := \frac{1}{B}\int_{1/B}^{\infty} c(\{t\})\,\frac{dt}{t^2}. \tag{2.1}
$$
*All discontinuities of $c(t)$ lie among rational fractions whose denominators belong to $\{A, B-2M, B-M, B, M, B-M+A, 2M-A\}$. For $(A,M,B) = (19,56,130)$, exact rational interval summation of (2.1) with tail bracketing $[w/(J+1), w(1/J + 1/J^2)]$ ($w = \int_0^1 c(t)\,dt$) certifies*
$$
\gamma \in [0.46467230,\; 0.46467308]. \tag{2.2}
$$

*(The integral (2.1) and exact rational bracket (2.2) are computed from scratch with pure `Fraction` arithmetic in `scripts/verify_e317_mixed.py`, without relying on any floating-point input.)*

---

## 3. Top-Band $p^2$ Closure and Complete Five-Band Congruences

Write $\widehat{q}_d = q_d / G$ and $\widehat{Z}_d = Z_d / G$.

### 3.1 Top-Band $p^2$ Divisibility After Admissible Cancellation

**Theorem 3.1 (Top-Band $p^2$ Closure).** *Let $n/2 < p \le n$ be prime and assume $p \mid G$ (so $c_p = 1$, Class A, hence $p < 2m - h$ and $p \le n - m + h$). Then for $d \in \{0,1\}$,*
$$
p^2 \mid Z_d - (L_n/p)\,q_d, \qquad\text{and hence}\qquad \widehat{Z}_d \equiv (L_n/p)\,\widehat{q}_d \pmod p. \tag{3.1}
$$

*Proof.* Set $X = L_n H_n$, $I_d = I(t^d R_h)$, and $P_d = q_d H_n - I_d$. Then
$$
Z_d - (L_n/p) q_d = q_d (X - L_n/p) - L_n P_d. \tag{3.2}
$$
In the first term, $p \mid q_d$ (by Proposition 2.1) and $X - L_n/p = L_n \sum_{1 \le j \le n,\, j \ne p} 1/j$ is divisible by $p$ because $p \parallel L_n$ and every remaining denominator is coprime to $p$; hence $p^2 \mid q_d(X - L_n/p)$.

For the second term, since $p \parallel L_n$, it suffices to show $v_p(P_d) \ge 1$. Write $n = p + v$ ($0 \le v < p$) and $c_j = (-j)^d C_j$. Splitting the poles of $t^d R_h$ into the left and right blocks gives
$$
P_d = \sum_{j=0}^{m} c_j H_j + \sum_{j=n-m}^{n} c_j (H_j - H_n). \tag{3.3}
$$
Check the $p$-adic valuation of every summand:
- For $v < j < p$, $v_p(\binom{n}{j}) = 1$ (since $v_p(n!) = 1$ while $j!,(n-j)!$ are $p$-units), so $p \mid c_j$ in the left block ($v < j \le m$) and $v_p(H_j) \ge 0$.
- In the right block with $n-m \le j < p$, the Class A condition $p \le n-m+h$ gives $j + h \ge p$, while $j < p$ and $h < p$ (as $h < 2m - p < p$). Hence Legendre's formula gives **two explicit factors of $p$**: $v_p(\binom{n}{j}) = 1$ and $v_p(\binom{j+h}{h}) = 1$, so $v_p(c_j) \ge 2$. Since $v_p(H_j - H_n) = -1$ (coming only from the $1/p$ term in $H_n$), each such summand satisfies $v_p(c_j(H_j - H_n)) \ge 1$.
- For the remaining right-block terms $j = p + y$ ($0 \le y \le v$), Lucas' theorem (including the sign $(-p-y)^d \equiv (-y)^d \pmod p$ and $(-1)^{p+y} = -(-1)^y$) gives $c_{p+y} \equiv -c_y \pmod p$. (If $v > m$, the appended indices $m < y \le v$ have $c_y = 0$.) Moreover $H_{p+y} - H_n = -\sum_{r=y+1}^{v} \frac{1}{p+r} \equiv H_y - H_v \pmod p$.

Combining the paired blocks in (3.3) modulo $p$ leaves
$$
P_d \equiv \sum_{y=0}^{v} c_y H_y - \sum_{y=0}^{v} c_y (H_y - H_v) = H_v \sum_{y=0}^{v} c_y = H_v q_d \equiv 0 \pmod p,
$$
because $v < p$ implies $v_p(H_v) \ge 0$ and $p \mid q_d$. Substituting into (3.2) proves $p^2 \mid Z_d - (L_n/p)q_d$. $\square$

### 3.2 Complete Five-Band Congruences for $(A,M,B) = (19,56,130)$

Set $H = n - m + h$ (not to be confused with harmonic numbers $H_i$).

**Theorem 3.2 (Five-Band Congruences).** *For $(A,M,B)=(19,56,130)$, $n = 130k + r$ ($0 \le r < 130$), and every $k \ge 19$, every prime $p$ in the five bands below satisfies, for $d \in \{0,1\}$,*
$$
\widehat{Z}_d \equiv (L_n/p)\,\lambda_j\,\widehat{q}_d \pmod p, \tag{3.4}
$$
*with:*

| Band $j$ | Prime range | $(j_{\text{div}}, b) = (\lfloor n/p\rfloor, \lfloor m/p\rfloor)$ | $c_p$ | $\lambda_j$ |
|---:|---|---|---:|---:|
| 1 | $n/2 < p \le n$ | $(1, 0)$ | $0$ or $1$ | $1$ |
| 2 | $m < p \le n/2$ | $(2, 1)$ | $1$ | $1/2$ |
| 3 | $n/4 < p \le n/3$ | $(3, 1)$ | $0$ | $-1/6$ |
| 4 | $n/5 < p \le m/2$ | $(4, 2)$ | $0$ | $1/12$ |
| 5 | $H/4 < p \le n/5$ | $(5, 2)$ | $0$ | $1/30$ |

*Proof.* First verify the parameter inequalities for $k \ge 19$ and $0 \le r \le 129$: $g = 18k + r - 1$, $H = 93k + r$, so $g < H/4 \iff 3r - 4 < 21k$, which holds for all $k \ge 19$ ($3\cdot 129 - 4 = 383 < 399 = 21\cdot 19$). Similarly $n < 4m$, $2m - h > n/2$, $H < 2m$, $H < 3n/4$, and $H \ge 3m/2$ hold for all $k \ge 19$.

- **Band 1 ($n/2 < p \le n$):** If $c_p = 0$, $Z_d \equiv (L_n/p)q_d \pmod p$ directly from $L_n H_i \equiv (L_n/p)\mathbf{1}_{i \ge p} \pmod p$ and $C_{n-y} \equiv -C_y \pmod p$ (or simply $Z_d = q_d L_n H_n - L_n P_d$). If $c_p = 1$, Theorem 3.1 gives (3.4).
- **Band 2 ($m < p \le n/2$):** Here $j_{\text{div}} = 2$, $b = 1$, $v = n - 2p$, $z = n - m - 1 - p$, $d' = p - m - 1$, $z = v + d'$, $g = v + 2d' + 1 < p$, and Class B gives $c_p = 1$ (since $0 \le v \le z < g < p$ and $z < N$). Every transition matrix from $M_0$ to $M_h$ in Proposition 1.1 has denominators dividing $h!(2m-1)!/(2m-h-1)!$, which are all $p$-units because $h < p$ and $p < 2m - h \le 2m - \ell - 1 < 2p$ for $0 \le \ell < h$. Thus it suffices to verify the ratio $\frac{1}{2}$ at $h = 0$.
  For $R_0$, every residue $C_i$ is divisible by $p$. By Wilson's theorem applied to $Q = q_0(R_0) = (-1)^m \binom{2m}{m}$,
  $$
  Q/p \equiv -(-1)^{d'}\frac{(d'!)^2}{(2d'+1)!} \pmod p.
  $$
  By the first-order lift in Proposition 2.1 and the Vandermonde convolution $\sum_{y=0}^v \binom{v+d'-y}{d'}\binom{d'+y}{d'} = \binom{v+2d'+1}{2d'+1} = \binom{g}{2d'+1}$,
  $$
  S := \sum_{y=0}^{v} \frac{C_y}{p} \equiv \frac{(-1)^{d'} v!(d'!)^2}{g!}\binom{g}{2d'+1} = \frac{(-1)^{d'}(d'!)^2}{(2d'+1)!} \equiv -Q/p \pmod p.
  $$
  By symmetry $R_0(-n-t) = R_0(t)$ we have $C_{n-y} = -C_y$, so on the right block $n-m \le i \le n$ the sum of $C_i/p$ is $-Q/p$, with the $i \ge 2p$ sub-block summing to $-S$. Using $L_n H_{sp+y} \equiv (L_n/p) H_s \pmod p$ ($H_0=0, H_1=1, H_2=3/2$),
  $$
  \frac{Z_0(R_0)}{p} \equiv (L_n/p)\left(\frac{Q}{p} + \frac{S}{2}\right) \equiv (L_n/p)\frac{Q}{2p} \pmod p.
  $$
  For the second row at $h=0$, Proposition 1.1 gives $2 q_1(R_0) + n q_0(R_0) = 0$ and $2 Z_1(R_0) + n Z_0(R_0) = L_n S_0(1)/m$. Since $p \mid (n-m)!$ while $m, g < p$, we have $p \mid S_0(1)$ and $p^2 \mid L_n S_0(1)$, so after dividing by $p$ both columns satisfy row $1 \equiv (-n/2)\cdot$ row $0 \pmod p$. Transporting along the $p$-unit recurrence to $h$ and dividing by $G/p$ gives $\widehat{Z}_d \equiv (L_n/p)\frac{1}{2}\widehat{q}_d \pmod p$.
- **Bands 3–5:** Here $(j_{\text{div}}, b) \in \{(3,1), (4,2), (5,2)\}$, $g, h < p$, and $c_p = 0$ (checked directly from $v < h + g$ and $z < p - 1 - h$). Put $v = n - j_{\text{div}}p$, $w = m - bp$, $z' = w + g$. Since $H \ge (b+1)p$, $z' \ge p - 1 - h$; hence any nonzero residue $C_{sp+y} \pmod p$ requires $0 \le y \le \min(v, p-1-h)$ and $g \le z' - y < p$, which forces $y \le w$. On this support, Lucas' theorem factors $C_{sp+y} \equiv (-1)^h (-1)^s \binom{j_{\text{div}}}{s} B_y \pmod p$ with $B_y$ independent of $s$, and truncation at $i \le m$ retains the complete blocks $0 \le s \le b$. Therefore
  $$
  q_d \equiv (-1)^h M_d S_b \pmod p, \qquad Z_d \equiv (-1)^h M_d (L_n/p) \left(-\sum_{s=0}^{j_{\text{div}}} (-1)^s \binom{j_{\text{div}}}{s} H_s\right) \pmod p,
  $$
  where $M_d = \sum_y (-y)^d B_y$ and $S_b = \sum_{s=0}^b (-1)^s \binom{j_{\text{div}}}{s} = (-1)^b \binom{j_{\text{div}}-1}{b}$. Integrating $(1-x)^{j_{\text{div}}-1}$ on $[0,1]$ yields the elementary identity $-\sum_{s=0}^{j_{\text{div}}} (-1)^s \binom{j_{\text{div}}}{s} H_s = 1/j_{\text{div}}$. Hence $\lambda_{j_{\text{div}}} = 1/(j_{\text{div}} S_b)$, yielding $\lambda_3 = -1/6$, $\lambda_4 = 1/12$, and $\lambda_5 = 1/30$. $\square$

*(All 260 finite cases $k=19,20$, $0 \le r < 130$ are independently verified in `scripts/verify_param_130.py`, and all $130$ residue-class interval checks are verified in `scripts/verify_e317_mixed.py`.)*

---

## 4. Uniform Robbins Height Certificate and Single-Endpoint Consequence

Define $f(x) = x\log x$ ($f(0)=0$) and
$$
\begin{aligned}
U(x) &= f(B) - f(A) - f(B-2M) + 2f(x) + f(x+B-M) - f(x-A) - f(x+M) - f(x+B), \\
V(y) &= f(A) + f(B) - 2f(y) - f(A-y) - f(B-y) + f(2M-y) - f(M) - f(M-y).
\end{aligned}
$$
Put $\alpha = B^{-1}\max_{x \ge A} U(x)$ and $\beta = B^{-1}\max_{0 \le y \le A} V(y)$. By Robbins' explicit Stirling bounds [Robbins 1955],
$$
\log N! = \left(N+\tfrac{1}{2}\right)\log N - N + \tfrac{1}{2}\log(2\pi) + \rho_N, \qquad
\frac{1}{12N} - \frac{1}{360N^3} < \rho_N < \frac{1}{12N} - \frac{1}{360N^3} + \frac{1}{1260N^5}.
$$
Substituting into the positive series $I(t^d R_h) = \sum_{j > h} j^d R_h(j)$ (with geometric tail cut at $j = 100Bk$) and the Chu–Vandermonde positive sum $|q_0| = \sum_{j=0}^h \binom{h}{j}\binom{n}{j}\binom{2m-j}{m}$ (with $|q_1|/|q_0| \in [1,n]$) cancels $\frac{1}{2}\log(2\pi)$ and leaves errors $O(\log k)$ uniformly in $0 \le r < B$. Combining with Proposition 2.2 ($\gamma \in [0.46467230, 0.46467308]$) and pure-rational bisection + $\operatorname{atanh}$ bounds (`scripts/verify_closure_constants.py` and `scripts/verify_e317_mixed.py`) yields, uniformly in $0 \le r < 130$,
$$
\log|\widehat{Z}_d| \le (0.47694550 + o(1))n, \qquad
\log|\widehat{q}_d| \le (0.47661553 + o(1))n. \tag{4.1}
$$

**Corollary 4.1 (Single-Endpoint Sign-Mixing Lower Bound).** *Assume an exception $\sum_{k=1}^n \delta_k (L_n/k) = 1$ ($\delta_k \in \{-1,0,1\}$) occurs at a sufficiently large $n$. For $\sigma \in \{-1, +1\}$, let $U_\sigma = \sum_{n/2 < p \le n,\, \delta_p = \sigma} \log p$ and let $V_\sigma$ be the sum of $\log p$ over bands 2–5 primes where $t_p = \sum_{i \le n/p} \delta_{ip}/i$ equals $\sigma \lambda_j$. Then*
$$
U_\sigma + V_\sigma \le (0.47694550 + o(1))n, \qquad
U_{-\sigma} > 0.02305\,n + V_\sigma. \tag{4.2}
$$

*Proof.* Every prime counted in $U_\sigma$ or $V_\sigma$ divides $\widehat{Z}_d - \sigma \widehat{q}_d$ for both $d = 0,1$ by Theorem 3.2. By Proposition 1.1 ($\det M_h \ne 0$), the two integers $\widehat{Z}_0 - \sigma \widehat{q}_0$ and $\widehat{Z}_1 - \sigma \widehat{q}_1$ cannot both vanish. Comparing the product of primes with (4.1) gives $U_\sigma + V_\sigma \le (0.47694550 + o(1))n$. Since an exception has $\delta_p \in \{-1,+1\}$ for all $p \in (n/2, n]$, $U_+ + U_- = \vartheta(n) - \vartheta(n/2) = (1/2 + o(1))n$, yielding $U_{-\sigma} > 0.02305\,n + V_\sigma$. $\square$

*Remark (Special Subset Case).* For the restricted subset equation $1 - \sum_{k \in A} 1/k = \pm 1/L_n$ ($\delta_k \in \{0,1\}$ for $k \ge 2$), all top-band primes have the same sign, so one of $U_+, U_-$ is $0$, contradicting (4.2) for all sufficiently large $n$. For the full three-value problem $\delta_k \in \{-1,0,1\}$, balanced top-band signs ($U_+ \approx U_- \approx n/4$) remain compatible with (4.2).

---

## 5. Unconditional $1/4$ Uniform Top-Band Lattice Barrier

Let $P_n = \prod_{n/2 < p \le n} p$, $X_n = L_n H_n$, and consider the two-dimensional top-band congruence lattice
$$
\Lambda_n = \{(u, v) \in \mathbb{Z}^2 : v \equiv u (L_n/p) \pmod p \text{ for all } n/2 < p \le n\}, \qquad
\mu_n = \min_{(u,v) \in \Lambda_n \setminus \{0\}} \max(|u|, |v|).
$$

**Theorem 5.1 (Uniform $1/4$ Barrier).** *For every sufficiently large integer $Y$, there exists $n \in [Y, 2Y]$ such that*
$$
\frac{\sqrt{P_n}}{2 n^{3/4}} \le \mu_n \le \lfloor \sqrt{P_n} \rfloor. \tag{5.1}
$$
*Consequently, $\limsup_{n\to\infty} (\log \mu_n)/n = 1/4$. In particular, no kernel construction, change of basis, or per-row gcd reduction can uniformly produce a nonzero vector in $\Lambda_n$ of height $\le \exp((1/4 - \delta)n)$ for any fixed $\delta > 0$.*

*Proof.* The upper bound $\mu_n \le \lfloor \sqrt{P_n} \rfloor$ holds for every $n$ by the pigeonhole principle applied to the $(\lfloor \sqrt{P_n} \rfloor + 1)^2 > P_n$ pairs $(i, j) \mapsto j - i X_n \bmod P_n$. Since $(X_n, P_n) = 1$, any shortest vector $(u_n, v_n)$ has $u_n v_n \ne 0$ for large $n$.

Suppose for contradiction that $\mu_n < \sqrt{P_n}/(2 n^{3/4})$ for every $n \in [Y, 2Y]$. For adjacent $n, n+1$, set $q = L_{n+1}/L_n \le n+1$, $D = \gcd(P_n, P_{n+1})$, $s = P_n / D$, and $r = P_{n+1} / D$. Every shared prime $p \mid D$ satisfies $v_n \equiv u_n(L_n/p)$ and $v_{n+1} \equiv u_{n+1} q (L_n/p) \pmod p$, so
$$
D \mid (v_{n+1} u_n - q v_n u_{n+1}).
$$
For large $n$, $n+1$ and $(n+1)/2$ cannot both be prime, so $rs \le n+1$. Under the contradictory assumption,
$$
\frac{|v_{n+1} u_n - q v_n u_{n+1}|}{D} \le \frac{(1+q)\mu_n \mu_{n+1}}{D}
< \frac{(1+q)\sqrt{rs}}{4(n(n+1))^{3/4}} \le \frac{1}{2}\left(1 + \frac{1}{n}\right)^{3/4} < 1,
$$
forcing $v_{n+1}/(u_{n+1} L_{n+1}) = v_n/(u_n L_n)$. Telescoping from $Y$ to $2Y$ yields
$$
\frac{L_{2Y}}{L_Y} = \left|\frac{v_{2Y} u_Y}{u_{2Y} v_Y}\right| \le \mu_{2Y} \mu_Y.
$$
By the Prime Number Theorem, $\log(L_{2Y}/L_Y) = Y + o(Y)$, whereas $\log(\mu_{2Y}\mu_Y) \le \frac{1}{2}\log P_{2Y} + \frac{1}{2}\log P_Y = \frac{3}{4}Y + o(Y)$, a contradiction. Combining (5.1) with $\log P_n = (1/2 + o(1))n$ gives $\limsup (\log \mu_n)/n = 1/4$. $\square$

---

## 6. Gallai Non-Homogeneous Two-Character Decomposition and Binary-Rank Obstruction

Write $L_n = d_n z_n^2$ with $d_n > 0$ squarefree, let $V = \{q \text{ prime} : q \mid d_n\}$, and let
$$
U = \{n/2 < p \le n : p \equiv 1 \pmod 4\} \cup \{n/3 < p \le n/2 : p \equiv 1 \pmod{24}\}, \qquad
\eta_n(p) = \left(\frac{L_n/p}{p}\right).
$$
For large $n$, $U \subseteq V$, $N = |V| \sim n/\log n$, and $m = |U| \sim (13/48)n/\log n$.

**Theorem 6.1 (Gallai Two-Character Decomposition & Homogeneous Comparison).** *For every sufficiently large $n$, there exist coprime squarefree integers $A, B > 1$ with $d_n = AB$ and $(35/96 - o(1))n \le \log A, \log B \le (61/96 + o(1))n$ such that, for every $p \in U$,*
$$
\eta_n(p) = \chi_A(p) + \chi_B(p), \tag{6.1}
$$
*where $\chi_A(\cdot) = (A/\cdot)$ and $\chi_B(\cdot) = (B/\cdot)$ (so exactly one term on the right is nonzero). However, the same matrix gives balanced coprime decompositions $d_n = A'B'$ satisfying $\chi_{A'}(p) + \chi_{B'}(p) = +1$ for every $p \in U$ regardless of whether $\eta_n(p)$ takes $-1$ values.*

*Proof.* Define a simple graph on $V$ by placing an edge between $p \in U$ and $q \in V \setminus \{p\}$ if and only if $(q/p) = -1$ (symmetric on $U \times U$ by quadratic reciprocity since every $p \in U$ satisfies $p \equiv 1 \pmod 4$). Let $E \in \mathbb{F}_2^{V\times V}$ be its adjacency matrix, $b \in \mathbb{F}_2^V$ its degree vector, and $M = E + \operatorname{diag}(b)$. Encoding a partition $d_n = AB$ by $x \in \mathbb{F}_2^V$ ($x_q = 0 \iff q \mid A$), the cross-part degree mod $2$ at $p$ is $(Mx)_p$ and the within-part degree mod $2$ is $b_p + (Mx)_p$.

Because $M$ is symmetric over $\mathbb{F}_2$ with diagonal equal to $b$, every $z \in \ker M$ satisfies $z^\top b = \sum_v z_v^2 M_{vv} = z^\top M z = 0$; hence $b \in \operatorname{im} M$ (the linear-algebraic proof of Gallai's even-degree partition theorem [Lovász, Problem 5.19]). Restricting to the $m$ rows $p \in U$ gives the consistent non-homogeneous system $M_U x = b_U$. Any solution forces the within-part product at every $p \in U$ to have Legendre symbol $+1$, so $\eta_n(p) = \chi_B(p)$ when $p \mid A$ and $\eta_n(p) = \chi_A(p)$ when $p \mid B$, proving (6.1). Assigning roughly half of the $\ge N - m$ free variables to $0$ and half to $1$ yields the balanced height bounds $(35/96 - o(1))n$ and $(61/96 + o(1))n$.

Conversely, solving the **homogeneous** system $M_U x = 0$ with the same free-variable balancing forces even cross-part degree at every $p \in U$, yielding $\chi_{A'}(p) + \chi_{B'}(p) = +1$ identically for all $p \in U$. Thus controlling only the size, smoothness, coprimality, or multiplicity of $(A,B)$ cannot distinguish an all-$+1$ endpoint from one with many $\eta_n(p) = -1$. $\square$

**Theorem 6.2 (Deterministic Binary-Rank Lower Bound).** *Let $\rho_n = \operatorname{rank}_{\mathbb{F}_2}(M_U)$. For every fixed $0 < \varepsilon < 1/2$,*
$$
\rho_n \gg_\varepsilon n^{1/2 - \varepsilon} \log n. \tag{6.2}
$$

*Proof.* Restrict $M_U$ to rows $P = \{n/2 < p \le n : p \equiv 1 \pmod 4\}$ and columns $Q = \{n/4 < q \le n/3\} \subset V \setminus U$, both of size $\asymp n/\log n$. Put $s = \lfloor n^{1/2-\varepsilon} \rfloor$. Each $s$-subset of $Q$ forms a distinct odd squarefree integer $a \le n^s$ producing the sign vector $((a/p))_{p \in P}$. If $J$ such integers $a$ yield the same vector $v \in \{\pm 1\}^P$, define $c_b = \prod_{p \mid b} v_p$ for all $b$ formed as products of $s$ primes in $P$ (so $b \equiv 1 \pmod 4$ is odd and squarefree, and $b \le n^s$) and $c_b = 0$ otherwise. By quadratic reciprocity, every such $a$ satisfies $\sum_{b \le n^s} c_b (b/a) = \binom{|P|}{s}$. Applying Heath-Brown's quadratic large sieve [Heath-Brown 1995, Corollary 2; see also Liu 2025, arXiv:2505.09637, eq. (10)] to odd squarefree moduli gives, for any fixed $\delta > 0$,
$$
J \binom{|P|}{s}^2 \ll_\delta (n^s + n^s) n^{2\delta s} \binom{|P|}{s} \ll_\delta n^{s(1+2\delta)} \binom{|P|}{s}.
$$
Since there are at most $2^{\rho_n}$ distinct column-combination vectors, $2^{\rho_n} \ge \binom{|Q|}{s} / J \gg_\delta \binom{|Q|}{s}\binom{|P|}{s} n^{-s(1+2\delta)}$. Using $\binom{r}{s} \ge (r/s)^s$ with $|P|, |Q| \asymp n/\log n$ and taking $\delta = \varepsilon/2$ yields $\rho_n \log 2 \ge (\varepsilon - o(1)) s \log n$, proving (6.2). $\square$

*(Finite checks of reciprocity cuts, non-homogeneous vs. homogeneous systems, and $10 \le n \le 256$ controls are verified in `scripts/verify_e317_reciprocity.py`. Conditional GRH/RH explicit-formula consequences are intentionally excluded from the unconditional theorem list.)*

---

## 7. Evidence-Level Ledger & References

| Item | Tier | Verification / Status |
|---|---|---|
| Exact determinant $\det M_h \ne 0$ (Prop. 1.1) | Tier 1 + Tier 2 | Proved above; verified on 456 + 392 fixtures in `scripts/verify_e317_mixed.py` |
| A/B valuation divisibility & $\gamma \in [0.46467230, 0.46467308]$ (Props. 2.1–2.2) | Tier 1 + Tier 2 | Proved above; certified in pure `Fraction` by `scripts/verify_e317_mixed.py` |
| Top-band $p^2$ closure & five-band congruences (Thms. 3.1–3.2) | Tier 1 + Tier 2 | Proved above for all $k \ge 19$; 260 cases verified in `scripts/verify_param_130.py`, 18,000 cases in `scripts/verify_closure_main_theorems.py` |
| Robbins height bounds $0.47694550n$ / $0.47661553n$ & sign-mixing (Cor. 4.1) | Tier 1 + Tier 2 | Proved above; pure `Fraction` certificate in `scripts/verify_closure_constants.py` & `scripts/verify_e317_mixed.py` |
| Uniform $1/4$ top-band lattice barrier (Thm. 5.1) | Tier 1 + Tier 2 | Proved above; shortest lattice vectors $n = 3..46$ checked in `scripts/verify_e317_mixed.py` |
| Gallai decomposition & Heath-Brown rank bound (Thms. 6.1–6.2) | Tier 1 + Tier 2 | Proved above; finite systems $n \le 256$ checked in `scripts/verify_e317_reciprocity.py` |
| Five-record short-interval & endpoint-drop theorem | Tier 1 + Tier 2 | Self-contained proof in [`Records_FiveRecord_Bounds_zh.md`](Records_FiveRecord_Bounds_zh.md); verified in `scripts/verify_317.py` |

### References

- **Hata (1993):** M. Hata, *Rational approximations to $\pi$ and some other numbers*, Acta Arith. 63 (1993), 335–349.
- **Heath-Brown (1995):** D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arith. 72 (1995), no. 3, 235–275.
- **Liu (2025):** Z. Liu, *Explicit quadratic large sieve inequality*, [arXiv:2505.09637](https://arxiv.org/abs/2505.09637).
- **Lovász (1979/1993):** L. Lovász, *Combinatorial Problems and Exercises*, North-Holland (Gallai even-degree partition, Problem 5.19 / 5.17).
- **Rhin–Viola (1996, 2001):** G. Rhin and C. Viola, *On a permutation group related to $\zeta(2)$*, Acta Arith. 77 (1996), no. 1, 23–56; *The group structure for $\zeta(3)$*, Acta Arith. 97 (2001), no. 3, 269–293.
- **Robbins (1955):** H. Robbins, *A remark on Stirling's formula*, Amer. Math. Monthly 62 (1955), no. 1, 26–29.
- **Rosser–Schoenfeld (1962):** J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), no. 1, 64–94.
