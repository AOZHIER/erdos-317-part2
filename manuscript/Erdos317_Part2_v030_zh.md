# 有符号调和和与 Erdős–Graham #317 Part 2（v0.3.1-preprint 自洽与引用补全版）

## 摘要

本文整理 Erdős–Graham 第 317 题第二问的无条件结构定理、自洽纸笔证明、精确整数/有理数证书、17 条原创 Lean 4.36.0 定理与未解决边界。设 $L_n = \operatorname{lcm}(1,\ldots,n)$。本版补齐了全部可推导细节与正式文献出处，覆盖：顶带同余、LCM 平台对数稀疏性（$\sum_{n\in E} 1/n < \infty$）、修正 CRT 桥接分解 $M_n = L_{\lfloor n/3\rfloor} D_n$、五记录短区间与端点下降定理、两行线性型精确行列式与五带同余（含顶带 $p^2$ 整除收口与纯有理 $\gamma \in [0.46467230, 0.46467308]$ 证书）、统一 $1/4$ 顶带格障碍、Gallai 非齐次二特征分解与 Heath-Brown 二元秩下界、$R_{m,h}$ 估值上界与 $n=168$ 精确尖峰反证、有符号循环同余改写以及多核 HNF 行列式坍缩审计。**本文没有声称解决所有充分大 $n$ 的全称严格性。**

## 无条件主结果与可推导索引

1. **顶带与第二带局部阻碍（Lean 4.36.0 核验）**：若 $n \in E$，对一切 $p \in (n/2, n]$ 必有 $\delta_p = \pm 1$ 且 $(L_n/p)^2 \equiv 1 \pmod p$；对第二带素数有 $L_n/p = 2(L_n/(2p))$、$2\delta_p + \delta_{2p} \ne 0$，且当 $p \equiv 1 \pmod{24}$ 时勒让德符号为 $+1$。见 `lean/Erdos317Part2.lean`、`lean/Bridge.lean`、`lean/Erdos317TopBandLCM.lean`、`lean/Erdos317HighestPowerDisjoint.lean`。
2. **LCM 平台间距与稀疏性**：不同平台例外不能落在 $(n_1, (6/5-\varepsilon)n_1]$ 内；结合定量素数定理 [Fiori–Kadiri–Swidinsky 2022, arXiv:2204.02588]，截至 $X$ 至多有 $\log X / \log(6/5) + O(1)$ 个例外平台，且 $\sum_{n\in E} 1/n < \infty$。见 `manuscript/Erdos317_Part2_Sparsity_QR.md`、`manuscript/Part2.pdf`。
3. **修正 CRT 桥接分解**：对 $m = \lfloor n/3 \rfloor$，$L_n = M_n Q_n$ 且 $M_n = L_m D_n$，其中 $\log D_n = O(\sqrt n)$、$D_{100} = 42$；假光滑残数 $540$（$n=20$）与 $91875$（$n=30$）表明单靠光滑性不能替代精确估值签名 $v_r(M_n) = \lfloor\log_r n\rfloor$。见 `manuscript/Corrected_Mn_CRT.md`、`scripts/verify_corrected_mn_crt.py`。
4. **五记录短区间与端点下降定理**：任意充分大 $[X, 1.26X]$ 存在 $B(n) > \exp((0.1301 - o(1))n)$；取等端点之后严格下降不早于 $(8/7 - o(1))n$；平台首个取等点满足 $f(n-1) \ge \exp(-(5/6 + o(1))n)$；结合 Gallagher 大筛 [Gallagher 1971; Shao 2014, arXiv:1409.7160]，长度 $e^{cn}$（$c < C_7 = 1177937/6010200$）的区间仅含 $O_c(1)$ 个可达分子。完整证明见 `manuscript/Records_FiveRecord_Bounds_zh.md`，有限验证见 `scripts/verify_317.py`。
5. **自洽线性型收口、统一 $1/4$ 格障碍与 Gallai/Heath-Brown 互反分解**（完整分步推导见 `manuscript/Closure_LinearForm_And_Reciprocity.md`）：
   - 差分递推证明 $\det M_h = (-1)^{m+h} L_n \frac{(2m-h-1)!(n-m+h)!}{(m!)^3 g!} \ne 0$；
   - A/B 局部 $p$-进规则与素数定理给出 $\gamma = B^{-1}\int_{1/B}^\infty c(\{t\})\,dt/t^2$，`scripts/verify_e317_mixed.py` 以纯有理 `Fraction` 独立认证 $(19,56,130)$ 的 $\gamma \in [0.46467230, 0.46467308]$；
   - 右块双 Legendre 估值与 Lucas 配对证得顶带 $p^2 \mid Z_d - (L_n/p)q_d$，并展开 $k \ge 19$ 全部五带同余系数 $(1, 1/2, -1/6, 1/12, 1/30)$；
   - 结合 Robbins 显式 Stirling 余项 [Robbins 1955] 与纯有理区间（`scripts/verify_closure_constants.py`、`scripts/verify_e317_mixed.py`），得 $\log|\widehat Z_d| \le (0.47694550 + o(1))n$、$\log|\widehat q_d| \le (0.47661553 + o(1))n$，推出任意充分大例外满足 $U_{-\sigma} > 0.02305\,n + V_\sigma$；
   - 证明顶带二维格最短向量满足 $\limsup_{n\to\infty}(\log \mu_n)/n = 1/4$（统一 $1/4$ 障碍）；
   - 由 Gallai 偶度二分 [Lovász, Problem 5.19] 构造非齐次系统 $M_U x = b_U$ 与齐次对照 $M_U x = 0$，并用 Heath-Brown 二次大筛 [Heath-Brown 1995; Liu 2025, arXiv:2505.09637] 证得确定性二元秩下界 $\rho_n \gg_\varepsilon n^{1/2-\varepsilon}\log n$（有限对照见 `scripts/verify_e317_reciprocity.py`）。
6. **$R_{m,h}$ 步阶尖峰反证、有符号循环同余与多核 HNF 坍缩**：
   - 在 $n = 168, p \in \{97, 107\}$ 给出精确估值三元组 $(3,3,4) \Rightarrow c_{168}(p) = 3 > 2$，反驳仅依赖 $p/n$ 的普适步阶等号（`manuscript/R_mh_StepFunction_Obstruction.md`、`scripts/verify_R_mh_step_function.py`）；
   - 按 [Lagarias 2010, Lemma 2.1] 将顶带同余改写为 $M\sum_{p\in T_n}\varepsilon_p/p - E/P = k \in \mathbb Z$（$k \ne 0, (k,M) = 1$）；精确整数多核 HNF 审计（`scripts/verify_hnf_multikernel.py`）证明扫描核族的列格行列式恒等于 $P_n$，坍缩为完整 CRT 格 $\Lambda_n$（`manuscript/HNF_Multikernel_Audit.md`、`manuscript/SignedCyclic_And_Method_Gaps.md`）。

## 形式化、有限验证与文献出处

- **Lean 4.36.0**：4 个原创模块共 17 条公开定理全部通过 `lake env lean -E warning` 与 `leanchecker -v`，零 `sorry`，仅依赖标准公理（`checks/audit.txt`、`lean/axioms.txt`）。
- **可移植 Python 复算**：`python -B scripts/run_v030_checks.py` 覆盖全部 14 项确定性整数/有理数脚本（`checks/v030_verification.txt`，`OVERALL_EXIT=0`）。
- **完整参考文献与原创边界**：详见 [`SOURCES.md`](../SOURCES.md) 与 [`DEAD_ENDS.md`](../DEAD_ENDS.md)。
