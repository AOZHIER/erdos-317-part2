# Signed-Cyclic Reformulation and Literature Method-Gap Synthesis (Erdős #317 Part 2)

Date: 2026-12-26. This note gives the exact signed-cyclic reciprocal reformulation of the top-band congruences and audits why existing cyclic-system, smooth-number, inverse-sieve, and Rhin–Viola construction results do not close the all-endpoint problem. It does not claim a resolution of Erdős–Graham Problem #317 Part 2.

---

## 1. Exact Signed-Cyclic Reduction

Let
$$
T_n = \{p \text{ prime} : n/2 < p \le n\}, \qquad
P = \prod_{p \in T_n} p, \qquad
M = \frac{L_n}{P}.
$$
Assume the top-band necessary conditions at a putative exception:
$$
M(P/p) \equiv \varepsilon_p \pmod p, \qquad \varepsilon_p \in \{-1, +1\}. \tag{1}
$$
Set $q_p = \varepsilon_p p$ and $E = \prod_{p \in T_n} \varepsilon_p \in \{-1, +1\}$. Then $\prod_{r \ne p} q_r = E \varepsilon_p (P/p)$, so (1) is equivalent to the signed cyclic system
$$
M \prod_{r \ne p} q_r \equiv E \pmod{|q_p|} \qquad (p \in T_n). \tag{2}
$$
The moduli $q_p$ are pairwise coprime and $\gcd(M, E) = 1$. Following the standard cleared-denominator equivalence for cyclic congruence systems [Lagarias 2010, Lemma 2.1], dividing by $P$ and summing yields the exact integer identity
$$
M \sum_{p \in T_n} \frac{\varepsilon_p}{p} - \frac{E}{P} = k, \qquad k \in \mathbb{Z}. \tag{3}
$$
Indeed, the integer $M \sum_{p \in T_n} \varepsilon_p (P/p) - E$ is divisible by every $p \mid P$ by (1), hence by $P$. Rewriting (3) as
$$
M \sum_{p \in T_n} \varepsilon_p (P/p) - E = k P \tag{4}
$$
immediately yields two unconditional constraints:
1. $k \ne 0$ (since $M > 1$ divides $M s_\varepsilon$ while $E = \pm 1$); and
2. $\gcd(k, M) = 1$ (reducing (4) modulo every prime $r \mid M$).

Equivalently, setting $s_\varepsilon = \sum_{p \in T_n} \varepsilon_p (P/p)$, (1) is equivalent to the single scalar CRT congruence
$$
M s_\varepsilon \equiv 1 \pmod P. \tag{5}
$$
A concrete deterministic anti-concentration target that would exclude all sufficiently large exceptions is therefore: for the signs forced by the LCM residue and some fixed $\delta > 0$,
$$
\left\| M \sum_{p \in T_n} \frac{\varepsilon_p}{p} \right\| \gg \exp\bigl(-(1/2 - \delta)n\bigr), \tag{6}
$$
whereas an exception forces the left-hand side to equal $1/P = \exp(-(1/2 + o(1))n)$.

---

## 2. Why Existing Cyclic-System and Giuga Bounds Do Not Transfer

- **Lagarias [2010, arXiv:0712.3954]:** Proves the correspondence between (2) and (3) and establishes finiteness and double-exponential bounds for signed cyclic systems with fixed coefficient $r \ge 2$ and fixed number of variables. Here $r = M = \exp((1/2 + o(1))n)$ moves with $n$ while $|T_n| = \pi(n) - \pi(n/2) \sim n/(2\log n)$ grows, so the recursive upper bound vastly exceeds $n$ and yields no contradiction.
- **Grau–Sánchez Galán [2026, arXiv:2612.08266]:** Establishes counting and size bounds for uniform-sign Giuga systems with fixed nonzero residues. In (1), signs $\varepsilon_p$ vary with $p$ and the cofactor $M = L_n/P$ is an endpoint-dependent smooth integer, so uniform-sign Giuga bounds do not apply.

---

## 3. Smooth-Number, Inverse-Sieve, and Hilbert-Cube Boundaries

At the corrected CRT factorization $L_n = M_n Q_n$ ($m = \lfloor n/3 \rfloor$, $Q_n = \prod_{m < p \le n} p$, $M_n = L_m D_n$ with $\log D_n = O(\sqrt n)$; see [`Corrected_Mn_CRT.md`](Corrected_Mn_CRT.md)), the smoothness parameter satisfies $y \asymp \log X$ for $X \asymp M_n$, while the deterministic modulus has $\log Q_n \sim 2n/3$ (or $\log P_n \sim n/2$ on the top band).

- **Croot–Mao–Pohoata–Yip [2026, arXiv:2607.15311]:** Reaches the critical prime cutoff $p \asymp \log N$ in a sharp inverse theorem for the quadratic large sieve, but its density hypothesis fails for the raw signed CRT set: $2^{|T_n|} = \exp(O(n/\log n)) \ll \sqrt{P} = \exp((1/4 + o(1))n)$. Periodic thickening meets the density threshold only at height order $P$, losing the target height bound and erasing the LCM valuation signature.
- **Croot–Mao–Yip [2026, arXiv:2603.14654]:** Gives inverse structure for Hilbert cubes in smooth numbers, but the restricted CRT set lacks the required subset-sum closure.

---

## 4. Multi-Kernel HNF Experiment and Full-Lattice Collapse

The exact integer script `scripts/verify_hnf_multikernel.py` (see [`HNF_Multikernel_Audit.md`](HNF_Multikernel_Audit.md)) constructs $747, 789, 659, 828$ top-valid odd double-pole kernel generators for $n = 60, 90, 120, 150$ using `Fraction` arithmetic and exact SymPy Hermite Normal Form. In all four cases, the HNF columns are $(P_n, 0)$ and $(d_n, 1)$ with $\det(H_n) = P_n$ identically. Thus the generated column lattice equals the **full** congruence lattice $\Lambda_n = \{(u,v) : v \equiv u Y_n \pmod{P_n}\}$, and $d_n$ is merely the canonical inverse $Y_n^{-1} \bmod P_n$. Under a hypothetical exception $Y_n \equiv 1 \pmod{P_n}$, the short column collapses to the diagonal $(1,1)$, so these finite non-diagonal exponents cannot prove strictness.

---

## 5. Construction Literature Boundary

- **Prellberg [2026, arXiv:2609.06895]:** Illustrates the Rhin–Viola / Viola–Zudilin mechanism where two factorial expansions of the *same coefficient vector* allow cell-by-cell selection of lower $p$-adic cost.
- **Brown [2026, arXiv:2604.20741]:** Develops a Mellin-transform / transfinite-diameter framework for rational approximations of integrals.
- **Hu [2026, arXiv:2608.01781]:** Improves factorial residue value-set bounds modulo a single prime, without controlling moving anti-diagonal families across all top-band primes simultaneously.

None of these papers addresses a moving modulus $P_n$ together with the strict top-band reserve $v_p(w) \ge v_p(G) + 1$ and two-point local classes. A genuine same-vector dual expansion or a deterministic rough signed-reciprocal anti-concentration bound (6) remains the primary open route.

---

## References

- F. Brown (2026), *Mellin transforms, transfinite diameter and rational approximations of integrals*, [arXiv:2604.20741](https://arxiv.org/abs/2604.20741).
- E. Croot, J. Mao, C. Pohoata, and C. H. Yip (2026), *A sharp inverse theorem for the quadratic large sieve*, [arXiv:2607.15311](https://arxiv.org/abs/2607.15311).
- E. Croot, J. Mao, and C. H. Yip (2026), *Hilbert cubes in sets with arithmetic properties*, [arXiv:2603.14654](https://arxiv.org/abs/2603.14654).
- J. M. Grau and R. Sánchez Galán (2026), *Size and counting bounds for Giuga's primality conjecture*, [arXiv:2612.08266](https://arxiv.org/abs/2612.08266).
- X. Hu (2026), *Factorial residues modulo a prime: beyond the square-root bound*, [arXiv:2608.01781](https://arxiv.org/abs/2608.01781).
- J. C. Lagarias (2010), *Cyclic systems of simultaneous congruences*, Int. J. Number Theory 6 (2010), no. 2, 219–245; [arXiv:0712.3954](https://arxiv.org/abs/0712.3954).
- T. Prellberg (2026), *Three Irrationality Results for the Dilogarithm: Rhin–Viola and Viola–Zudilin Constructions at $-1/4$, $1/5$, and $-1/3$*, [arXiv:2609.06895](https://arxiv.org/abs/2609.06895).
