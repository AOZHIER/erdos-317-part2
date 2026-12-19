# Erdos-Graham Problem #317 (Part 2): LCM-Plateau Sparsity, Quadratic-Reciprocity Obstructions, and Lean 4 Verification

> **Authors**: Ao Yuan (袁奥, First Author) and Qikai Gao (高祺凯, Second Author)  
> **Problem Reference**: Erdős–Graham (1980), [`erdosproblems.com/317`](https://www.erdosproblems.com/317), Google DeepMind *Formal Conjectures* (`erdos_317.variants.claim2`).  
> **Scope & Honesty**: This repository establishes **unconditional partial results** (logarithmic LCM-plateau sparsity, exact Gauss quadratic-reciprocity obstructions, finite exact verification, and zero-`sorry` Lean 4.36.0 proofs of the algebraic/QR core). **It does NOT claim a full resolution of Erdős #317 Part 2 for all sufficiently large $n$.**

---

## 1. Problem Statement

Let $L_n := \operatorname{lcm}(1, 2, \dots, n)$. Erdős–Graham Problem #317 (Part 2) asks whether for all sufficiently large $n$, every nonzero signed reciprocal sum with $\delta_k \in \{-1, 0, 1\}$ satisfies
$$\left|\sum_{k=1}^{n} \frac{\delta_k}{k}\right| > \frac{1}{L_n}.$$
Since the non-strict inequality $\ge 1/L_n$ is immediate, an exception at $n$ is equivalent to the integer equation
$$\sum_{k=1}^{n} \delta_k \frac{L_n}{k} = \pm 1 \qquad (\delta_k \in \{-1, 0, 1\}).$$

---

## 2. Main Results

1. **Lemma 1 (Top-Band Congruence, Lean 4 verified)**: If $n$ is an exception, then for every prime $p \in (n/2, n]$, $\delta_p \in \{-1, 1\}$ and
   $$\left(\frac{L_n}{p}\right)^2 \equiv 1 \pmod p.$$
2. **Theorem 1 (Unconditional LCM-Plateau Spacing & Logarithmic Sparsity, core Lean 4 verified)**: For every fixed $\varepsilon > 0$ and all sufficiently large $n_1 < n_2$ on distinct LCM plateaus ($L_{n_1} \ne L_{n_2}$) with $n_2 \le \left(\frac{6}{5} - \varepsilon\right) n_1$, at most one of $n_1, n_2$ can be an exception. Consequently, all exceptions $n \le X$ lie in at most
   $$\frac{\log X}{\log(6/5)} + O(1) \le 5.49\log X + O(1)$$
   distinct LCM plateaus (exponentially sparse in LCM plateaus).
3. **Theorem 2 (Quadratic-Reciprocity Obstructions & Global Jacobi Cancellation, core Lean 4 verified)**:
   - Let $\mathcal S_1 = \{p \in (n/2, n] : p \equiv 1 \pmod 4\}$, $S_1 = \prod_{p\in\mathcal S_1} p$, $S_3 = \prod_{n/2 < p \le n,\, p\equiv 3\pmod 4} p$, and $N_{\mathrm{top}} = L_n / (S_1 S_3)$. Every exception must satisfy
     $$\left(\frac{L_n / p}{p}\right) = +1 \quad (\forall p \in \mathcal S_1), \qquad \left(\frac{N_{\mathrm{top}} S_3}{S_1}\right) = +1.$$
   - On the second layer $k = 2$, for every prime $p \in (n/3, n/2]$ with $p \equiv 1 \pmod{24}$, the free choices $\delta_p, \delta_{2p} \in \{-1, 0, 1\}$ still unconditionally force $\left(\frac{L_n / p}{p}\right) = +1$.
4. **Finite Exact Verification & Structural Bridge to Erdős #288**:
   - Exact meet-in-the-middle search verifies that for $1 \le n \le 14$, equality $1/L_n$ occurs **if and only if $n \in \{1, 2, 3, 4\}$**.
   - Across $10 \le n \le 2000$ ($1988$ endpoints with $\mathcal S_1 \ne \emptyset$), the single global Jacobi symbol kills $966/1988$ ($48.6\%$), and pointwise QR leaves **zero survivors for all $89 \le n \le 2000$** (largest survivor $n = 88$).
   - The top-band obstruction $(L_n/p)^2 \equiv 1 \pmod p$ coincides symbol-for-symbol with the $g = 1$ ($\operatorname{den}(H_n) = L_n$) top-band sub-target (M3-A) of Erdős–Graham Problem #288 ($x = 0, h = 2$).

---

## 3. Repository Layout & One-Command Reproduction

```text
erdos-317-part2/
├── README.md
├── CITATION.cff
├── LICENSE
├── manuscript/
│   ├── Erdos317_Part2_Sparsity_QR.md    # Full exposition (English + Chinese study notes)
│   └── Erdos317_Part2_Sparsity_QR.tex   # Ready-to-compile LaTeX short note (Integers / arXiv style)
├── scripts/
│   └── verify_erdos317_part2.py         # Pure stdlib exact arithmetic verifier (zero floats)
└── lean/
    ├── Erdos317Part2.lean               # 6 zero-sorry Lean 4.36.0 theorems
    ├── Erdos317Part2AxiomCheck.lean     # Per-declaration #print axioms script
    └── axioms.txt                       # Recorded Lean 4.36.0 axiom audit output
```

### Reproduce Exact Arithmetic Checks (Python 3.10+, Standard Library Only)
```bash
python -B scripts/verify_erdos317_part2.py
```

---

## 4. Transparency & AI Disclosure

AI coding and proof-exploration assistants were used during exploratory literature checks, script generation, and Lean 4 tactic drafting. All finite arithmetic checks run deterministically in pure Python integer arithmetic, and the core algebraic/QR lemmas in `lean/Erdos317Part2.lean` are mechanically verified by the Lean 4.36.0 kernel (zero `sorry`, standard axioms only).
