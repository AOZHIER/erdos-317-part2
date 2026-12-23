# On the Strict Lower Bound for Signed Harmonic Sums (Erdős–Graham Problem #317, Part 2)

> **Author**: Ao Yuan (袁奥)
> **Date**: December 23, 2026 (Preprint v0.2.0)
> **Target Venues**: *Integers* (Short Note) / arXiv (`math.NT`).
> **Scope**: Establishes unconditional logarithmic LCM-plateau sparsity, exact Gauss quadratic-reciprocity obstructions (top-band and $k=2$ mod-$24$ layer), exact finite verification ($n \le 200000$ by interval certificates, $n \le 2000$ QR), and Lean 4.36.0 machine verification of the core lemmas. Does **not** claim a complete resolution of Erdős #317 Part 2 for all sufficiently large $n$.

---

## 1. Introduction and Statement of Results

Let $L_n := \operatorname{lcm}(1, 2, \dots, n)$. Erdős and Graham (1980, see also `erdosproblems.com/317` and Google DeepMind *Formal Conjectures* `erdos_317.variants.claim2`) asked whether for all sufficiently large $n$, every choice of $\delta_1, \dots, \delta_n \in \{-1, 0, 1\}$ with $\sum_{k=1}^n \frac{\delta_k}{k} \ne 0$ satisfies the strict lower bound
$$
\left|\sum_{k=1}^{n} \frac{\delta_k}{k}\right| > \frac{1}{L_n}. \tag{1.1}
$$
Since $L_n \sum_{k=1}^n \frac{\delta_k}{k} \in \mathbb Z$, the non-strict bound $\ge 1/L_n$ is immediate, and an integer $n \ge 1$ fails (1.1) (call such $n$ an **exception**) if and only if there exist $\delta_1, \dots, \delta_n \in \{-1, 0, 1\}$ such that
$$
\sum_{k=1}^{n} \delta_k \frac{L_n}{k} = \pm 1. \tag{1.2}
$$
Small exceptions exist for $n \in \{1, 2, 3, 4\}$ (e.g., $\frac{1}{3} - \frac{1}{4} = \frac{1}{12} = \frac{1}{L_4}$). In this note we establish two elementary yet surprisingly rigid obstructions to (1.2), and record their structural bridge to Erdős–Graham Problem #288.

**Lemma 1 (Top-Band Congruence).** *If $n \ge 2$ is an exception to (1.1), then for every prime $p \in (n/2, n]$, we have $\delta_p \in \{-1, 1\}$ and*
$$
\left(\frac{L_n}{p}\right)^2 \equiv 1 \pmod p. \tag{1.3}
$$

**Theorem 1 (Unconditional LCM-Plateau Spacing and Logarithmic Sparsity).** *Fix any $\varepsilon \in (0, 1/5)$. For all sufficiently large integers $n_1 < n_2$ lying on distinct LCM plateaus ($L_{n_1} \ne L_{n_2}$) and satisfying*
$$
n_2 \le \left(\frac{6}{5} - \varepsilon\right) n_1,
$$
*at least one of $n_1, n_2$ satisfies (1.1). Consequently, all exceptions $n \le X$ lie in at most*
$$
\frac{\log X}{\log(6/5)} + O(1) \le 5.49\,\log X + O(1)
$$
*distinct LCM plateaus.*

**Theorem 2 (Gauss Quadratic-Reciprocity Obstructions and Global Jacobi Cancellation).** *Let $n \ge 10$ be an exception to (1.1). Split the top-band primes modulo $4$ as*
$$
\mathcal S_1 := \{p \in (n/2, n] : p \equiv 1 \pmod 4\},\quad S_1 := \prod_{p \in \mathcal S_1} p,\qquad
\mathcal S_3 := \{p \in (n/2, n] : p \equiv 3 \pmod 4\},\quad S_3 := \prod_{p \in \mathcal S_3} p,
$$
*and set $N_{\mathrm{top}} := L_n / (S_1 S_3)$. Write $\operatorname{sf}(L_n) = S_1 S_3 M_{\mathrm{mid}} Q_{\mathrm{lo}}(n)$ where $M_{\mathrm{mid}} = \prod_{\sqrt n < p \le n/2} p$ and $Q_{\mathrm{lo}}(n) = \prod_{q \le \sqrt n,\, 2\nmid\lfloor\log_q n\rfloor} q$. Then:*
1. *(Pointwise top-band QR)* $\left(\frac{L_n / p}{p}\right) = +1$ for every $p \in \mathcal S_1$;
2. *(Global Jacobi cancellation)* All $\binom{|\mathcal S_1|}{2}$ internal cross-symbols cancel by Gauss quadratic reciprocity, yielding
   $$
   \left(\frac{N_{\mathrm{top}} S_3}{S_1}\right) = \left(\frac{S_3 M_{\mathrm{mid}} Q_{\mathrm{lo}}(n)}{S_1}\right) = +1; \tag{1.4}
   $$
3. *($k = 2$ layer mod-$24$ obstruction)* For every prime $p \in (\max(\sqrt n, n/3), n/2]$ with $p \equiv 1 \pmod{24}$, we likewise have $\left(\frac{L_n / p}{p}\right) = +1$.

**Proposition 3 (Finite Exact Verification).**
1. *For $1 \le n \le 200000$, equality $|\sum_{k=1}^n \delta_k/k| = 1/L_n$ holds if and only if $n \in \{1, 2, 3, 4\}$.*
2. *Across all $1988$ integers $10 \le n \le 2000$ with $\mathcal S_1 \ne \emptyset$, the single global Jacobi symbol (1.4) equals $-1$ for $966/1988$ ($48.6\%$) of endpoints, and pointwise Theorem 2(1) eliminates every integer in $89 \le n \le 2000$ (the largest survivor is $n = 88$).*

---

## 2. Proofs

### Proof of Lemma 1
Let $p \in (n/2, n]$ be prime. Since $2p > n$, the only integer $k \in \{1, \dots, n\}$ divisible by $p$ is $k = p$, and $p \parallel L_n$. Hence $p \mid (L_n / k)$ for every $k \in \{1, \dots, n\} \setminus \{p\}$. Reducing (1.2) modulo $p$ gives
$$
\delta_p \cdot \frac{L_n}{p} \equiv \pm 1 \pmod p.
$$
Since $\pm 1 \not\equiv 0 \pmod p$, we must have $\delta_p \ne 0$, hence $\delta_p \in \{-1, 1\}$. Squaring both sides and using $\delta_p^2 = 1$ yields $(L_n/p)^2 \equiv 1 \pmod p$. $\square$

### Proof of Theorem 1
Suppose $n_1 < n_2$ are both exceptions to (1.1) with $L_{n_1} \ne L_{n_2}$ and $n_2 = (1 + t) n_1$, where $0 < t \le \frac{1}{5} - \varepsilon$. Since $L_{n_1} \mid L_{n_2}$ and $L_{n_1} \ne L_{n_2}$, the ratio $M := L_{n_2} / L_{n_1}$ is an integer $\ge 2$. By the Prime Number Theorem ($\psi(x) = \log L_x = (1 + o(1))x$),
$$
\log M = \psi(n_2) - \psi(n_1) = (t + o(1))\,n_1.
$$
Consider the shared top-band primes $\mathcal P_{\mathrm{same}} := \{p \text{ prime} : n_2/2 < p \le n_1\}$ and their product $P := \prod_{p \in \mathcal P_{\mathrm{same}}} p$. By the Prime Number Theorem ($\vartheta(x) = \sum_{p \le x} \log p = (1 + o(1))x$),
$$
\log P = \vartheta(n_1) - \vartheta(n_2 / 2) = \left(1 - \frac{1 + t}{2} + o(1)\right) n_1 = \left(\frac{1 - t}{2} + o(1)\right) n_1.
$$
For every $p \in \mathcal P_{\mathrm{same}}$, we have $p \in (n_1/2, n_1] \cap (n_2/2, n_2]$, so $p \parallel L_{n_1}$ and $p \parallel L_{n_2}$, hence $L_{n_2}/p = M \cdot (L_{n_1}/p)$. By Lemma 1 at both $n_1$ and $n_2$,
$$
1 \equiv \left(\frac{L_{n_2}}{p}\right)^2 = M^2 \left(\frac{L_{n_1}}{p}\right)^2 \equiv M^2 \pmod p,
$$
so $p \mid (M^2 - 1)$ for every $p \in \mathcal P_{\mathrm{same}}$. Since the primes in $\mathcal P_{\mathrm{same}}$ are distinct, $P \mid (M^2 - 1)$. However, $M \ge 2$ implies $M^2 - 1 > 0$, while $t \le \frac{1}{5} - \varepsilon$ implies
$$
2t < \frac{1 - t}{2} \iff t < \frac{1}{5},
$$
so for all sufficiently large $n_1$ we have $\log(M^2 - 1) < 2\log M = (2t + o(1)) n_1 < \left(\frac{1-t}{2} + o(1)\right) n_1 = \log P$, i.e. $0 < M^2 - 1 < P$, contradicting $P \mid (M^2 - 1)$.

To retain a bounded additive error at the limiting coefficient, select the first exception on each exceptional plateau and write these representatives in increasing order. If there are only finitely many, both conclusions are immediate. Otherwise let $n<m$ be consecutive representatives. The unconditional bound of Fiori, Kadiri and Swidinsky ([arXiv:2204.02588](https://arxiv.org/abs/2204.02588)) gives $\psi(x)=x+O(x/(\log x)^2)$. The same estimate holds for $\vartheta$ since higher prime powers contribute $O(\sqrt{x}(\log x)^2)$.

When $m\le 2n$, insert these estimates in $\log P<2\log M$ to obtain $n-m/2<2(m-n)+O(n/(\log n)^2)$, uniformly. Thus $m/n\ge6/5-C/(\log n)^2$ for some absolute $C>0$. This also holds when $m>2n$. For large $n$ the right side exceeds one, so $\log m-\log n\ge\log(6/5)-C/(\log n)^2$. The spacing result with $\varepsilon=1/10$ gives eventual growth by a factor exceeding $1.1$. Thus the logarithms of the representatives grow at least linearly in their indices, and the errors have bounded sum. Telescoping up to the last representative at most $X$ gives at most $\log X/\log(6/5)+O(1)$ such plateaus.

Furthermore, the reciprocal sum over all exceptional integers converges. Indeed, for a sufficiently large fixed $K$, the estimate for $\vartheta$ gives a prime in $(n,n+Kn/(\log n)^2]$ for all sufficiently large $n$, by subtraction at the endpoints. This prime ends the current plateau at the latest just before it. The exceptional integers on the plateau with first representative $n$ contribute at most $O(1/(\log n)^2)$ in total, which is summable as above.

### Proof of Theorem 2
1. For $p \in \mathcal S_1$, $p \equiv 1 \pmod 4 \implies \left(\frac{-1}{p}\right) = +1$. By Lemma 1, $L_n/p \equiv \pm 1 \pmod p$, so $\left(\frac{L_n/p}{p}\right) = \left(\frac{\pm 1}{p}\right) = +1$.
2. Taking the product over all $p \in \mathcal S_1$:
   $$
   1 = \prod_{p \in \mathcal S_1} \left(\frac{L_n/p}{p}\right) = \left(\frac{N_{\mathrm{top}} S_3}{S_1}\right) \prod_{\substack{\{p, q\} \subset \mathcal S_1 \\ p \ne q}} \left(\frac{q}{p}\right)\left(\frac{p}{q}\right).
   $$
   Because every $p, q \in \mathcal S_1$ satisfies $p \equiv q \equiv 1 \pmod 4$, Gauss quadratic reciprocity gives $\left(\frac{q}{p}\right)\left(\frac{p}{q}\right) = +1$ for every unordered pair, yielding $\left(\frac{N_{\mathrm{top}} S_3}{S_1}\right) = +1$. Removing squares from $N_{\mathrm{top}} S_3$ leaves $S_3 M_{\mathrm{mid}} Q_{\mathrm{lo}}(n)$ (coprime to $S_1$).
3. Let $p \in (\max(\sqrt n, n/3), n/2]$ with $p \equiv 1 \pmod{24}$. Then $p \parallel L_n$, and the only multiples of $p$ in $\{1, \dots, n\}$ are $p$ and $2p$. Multiplying (1.2) by $2$ and reducing modulo $p$ gives
   $$
   (2\delta_p + \delta_{2p}) \cdot \frac{L_n}{p} \equiv \pm 2 \pmod p.
   $$
   Since $\delta_p, \delta_{2p} \in \{-1, 0, 1\}$ and $\pm 2 \not\equiv 0 \pmod p$, we must have $c := 2\delta_p + \delta_{2p} \in \{-3, -2, -1, 1, 2, 3\}$. Because $p \equiv 1 \pmod{24}$, we have $p \equiv 1 \pmod 8$ and $p \equiv 1 \pmod 3$, hence $\left(\frac{-1}{p}\right) = \left(\frac{2}{p}\right) = \left(\frac{3}{p}\right) = +1$. Therefore $\left(\frac{c}{p}\right) = \left(\frac{\pm 2}{p}\right) = +1$, forcing $\left(\frac{L_n/p}{p}\right) = +1$. $\square$

---

## 3. Structural Bridge to Erdős #288 and Remaining Open Barrier

Suppose $n,c$ are positive integers with $H_n+1/c+1/(c+1)\in\mathbb Z$, and write $H_n=U/Q$ in lowest terms with $Q>0$. Put $g=L_n/Q$. Since $(2c+1)/(c(c+1))$ is reduced, $Q=c(c+1)$ and $U\equiv-(2c+1)\pmod Q$. At a top-band prime $p$, reduction gives $gU=L_nH_n\equiv L_n/p\not\equiv0\pmod p$. Thus $p\nmid g$, so $p\mid Q$ and $U^2\equiv 4Q+1\equiv1\pmod p$. Consequently $(L_n/p)^2\equiv g^2\pmod p$. When $g=1$ this recovers the same necessary congruence.

The first version incorrectly described $g=1$ as a density-one case among all positive integers. For $u=3^j$ with $j\ge1$ and $2u\le n<3u$, all terms of $L_nH_n$ except those at $u,2u$ vanish modulo 3. The remaining terms sum to $3L_n/(2u)$, so $3\mid\gcd(L_n,L_nH_n)=g$. Up to $3u-1$ this interval alone supplies $u$ exceptions to $g=1$, ruling out density one.

The spacing and summability arguments still allow infinitely many isolated exceptional plateaus.

## 4. Finite verification and formalization

Exact integer arithmetic certifies that among $1\le n\le200000$ equality occurs precisely at $1,2,3,4$. The sums $1$, $1/2$, $1/2-1/3$ and $1/3-1/4$ give the four witnesses. The remaining interval is partitioned into 18117 blocks $[a,b]$ of constant $L_n$. Each row supplies a prime $p$ and a residue $r$ with $p\le a\le b<2p$, $0<r<p$, $L_a\bmod p^2=pr$ and $r^2\not\equiv1\pmod p$. The top-band lemma excludes every integer of that block. An independent replay reconstructs the prime powers by trial division, updates the LCM at each jump and checks the full coverage and each row.

See the [certificate](../scripts/cover.csv), [replay](../scripts/replay.py) and [recorded computations](../checks/finite.txt). The original [six Lean lemmas](../lean/Erdos317Part2.lean) and [four additional theorems](../lean/Bridge.lean) have a [per-declaration audit](../checks/audit.txt). The analytic estimates, global Jacobi cancellation, and certificate replay are outside that Lean verification. See the [README](../README.md) for commands.
