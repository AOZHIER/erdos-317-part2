# Multi-kernel HNF audit for the unsigned second-order lattice

Date: 2026-12-26. This is a finite exact experiment, not an asymptotic theorem.

## 1. Construction

For each `n`, each `m` in `ceil(n/10)..floor(3n/7)` with step `floor(n/30)`, and each pair `(h1,h2)` with

```
0 <= h1,h2 <= min(2m,floor(n/3)),   h1+2h2 <= 2m,
```

the script `verify_hnf_multikernel.py` forms the odd kernel factors

```
(2t+n) * prod_{j=shift+1}^{h1}(t-j)(t+n+j)
* prod_{j=1}^{h2}(2t-2j+1)(2t+2n+2j-1),
```

with `shift` equal to `0`, `floor(h1/3)`, or `floor(2h1/3)` (discarding shifts that remove the whole zero block). The denominator is the double shell `[0,m]` from `verify_generalized_kernels.py`.

Every generator is computed with `Fraction` arithmetic. `audit_case` checks positivity, exact partial fractions, integrality, and the strict top-band reserve. The wrapper independently recomputes

```
Y = sum_{k=1}^n (L_n/k)^2,   P = product_{n/2<p<=n} p,
```

then asserts `p | w` for every top-band prime and `(v-uY) mod P = 0` for every generator. Duplicate `(u,v)` pairs are removed.

## 2. Exact HNF step

Let `A_n` be the `2 x r` integer matrix whose columns are the surviving generator pairs `(u_i,v_i)`. The script computes the column lattice basis `H_n = hermite_normal_form(A_n)` using SymPy's exact integer HNF. For each HNF column `(u,v)`, it independently asserts `(v-uY) mod P = 0` and `p | (uY-v)` for every top-band `p`. No floating point enters the arithmetic or the congruence tests. Decimal logarithms are printed only after all integer assertions pass.

The observed HNF has columns `(D_n,0)` and `(d_n,1)`. In all four runs, exact integer comparison gives `D_n=P_n`, where `P_n` is the full top-band modulus. Therefore the generated column lattice has determinant `P_n` and equals the full congruence lattice `Lambda_n={(u,v): v-uY_n == 0 (mod P_n)}`. The second column is consequently just the canonical inverse representative `d_n == Y_n^{-1} (mod P_n)`, obtained here through the kernel generators. It is not an additional p-adic reduction.

## 3. Reproducible outputs

Command:

```sh
python -B scripts/verify_hnf_multikernel.py --n 60 90 120 150
```

All rows below have `TOP_RESERVE=PASS` and `MOD_P=PASS` for every generator and every HNF column.

| n | generators | HNF columns `(D_n,0),(d_n,1)` | `log d_n/n` |
|---:|---:|---|---:|
| 60 | 747 | `(297194980009,0)`, `(22969882261,1)` | `0.3976241621310255693` |
| 90 | 789 | `(1816798556036292277,0)`, `(100512442545385611,1)` | `0.4349895324574242284` |
| 120 | 659 | `(16439934720872708899318057,0)`, `(12710341251211473481506051,1)` | `0.4817038180477599253` |
| 150 | 828 | `(36636239935718824455074248003,0)`, `(15116010703870527186129534383,1)` | `0.4325703466962766820` |

For comparison, the other HNF column has `log D_n/n` equal to `0.4402942376449190132`, `0.4671511954546404776`, `0.4838479637560617633`, and `0.4384722361569163092`, respectively. These are exact integer outputs followed by decimal reporting.

## 4.1 Canonical inverse diagnostic beyond the generator scan

Because the HNF determinant is exactly `P_n`, the relevant unrestricted benchmark is `d_n=min(r_n,P_n-r_n)`, where `r_n=Y_n^{-1} mod P_n`. Direct integer computation gives:

| n | `log(P_n)/n` | `log(d_n)/n` |
|---:|---:|---:|
| 500 | 0.4959218740 | 0.4886234167 |
| 600 | 0.4765935124 | 0.4753241619 |
| 800 | 0.4854518594 | 0.4833831616 |
| 1000 | 0.4816908209 | 0.4796014224 |
| 1500 | 0.4997178975 | 0.4990306700 |
| 2000 | 0.4917969676 | 0.4890102836 |

The `n=1500` value is already within `0.00097` of the half-height threshold. This is finite evidence against expecting a fixed sub-half margin from generic CRT inversion.

## 4. What this does and does not prove

The finite experiment proves the following conditional-on-the-listed-generator-enumeration statement for each displayed `n`: the explicit integer `d_n` satisfies `d_n Y_n == 1 (mod P_n)` and has `log d_n/n < 0.50`. Since `D_n=P_n`, this is exactly the canonical CRT inverse height for these four finite moduli. It does not show that the kernel family improves on the unrestricted CRT lattice. The calculation uses the actual value of `Y_n`; all four displayed `n` are non-exceptional. Under the hypothetical exceptional congruence `Y_n == 1 (mod P_n)`, the full lattice HNF would instead be `(P_n,0),(1,1)`, so the only short second column is diagonal. Hence these finite non-diagonal columns cannot themselves contradict an exception.

It does **not** prove an eventual bound. The generator set depends on a coarse `n`-dependent grid, the HNF index can jump with `n`, and no periodic p-adic lower bound controls `gcd` of all generator coordinates. In particular, the data do not imply `limsup log d_n/n < 0.50`, nor do they imply that the same finite parameter cells recur with a stable determinant. A proof would need an independent arithmetic theorem controlling the least representative of `Y_n^{-1} mod P_n` (or proving a strict margin below `exp(n/2)`). The HNF index itself is already exactly `P_n`, so no further determinant saving is available from this scanned family.

There is also no hidden use of a free CRT label. The only congruence used is the directly checked relation inherited from each exact kernel triple. The HNF operation combines those triples over the integers, so the relation remains valid automatically.

## 5. Inverse-sieve boundary

This HNF route is distinct from a larger-sieve attack. For the signed top-band set `S_T={sum eps_p P_n/p}`, `|S_T|=2^{|T|}=exp(O(n/log n))`, whereas `sqrt(P_n)=exp((1/4+o(1))n)`. Thus current inverse-sieve and quadratic inverse theorems fail their density hypothesis by an exponential factor. Thickening by `P_n`-periods reaches the density threshold only after introducing a height range of order at least `P_n`, which loses the desired height conclusion. The corrected factor `M_n=L_n/Q_n=L_floor(n/3)D_n` with `log D_n=O(sqrt(n))` changes the smooth factor by subexponential size and does not create a common varying modulus for a larger-sieve argument.

## 6. Next proof target

The correct next target is no longer a larger kernel family. One must control the CRT inverse representative itself, for example by a cross-band invariant that forces `Y_n^{-1} mod P_n` away from the full interval `[0,P_n)`, or by proving a strict explicit bound for `P_n` and the inverse. The HNF scan supplies no asymptotic improvement and should be treated as a finite diagnostic.
