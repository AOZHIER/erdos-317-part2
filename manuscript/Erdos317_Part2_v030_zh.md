# 有符号调和和与 Erdős–Graham #317 Part 2

## 摘要

本文整理 #317 Part 2 的无条件结构定理、精确有限证书和未解决边界。设 $L_n=\operatorname{lcm}(1,\ldots,n)$。我们给出顶带同余、LCM 平台间距、修正 CRT 目标、五记录短区间界、Gallai 偶度二分和二阶双极点核审计。对两行线性型，补齐顶带公共因子约分后的逐项 $p^2$ 整除证明。参数 $(19,56,130)$ 的 Robbins 纯有理证书给出
\[
\log|\widehat Z_d|\le(0.47694550+o(1))n,\qquad
\log|\widehat q_d|\le(0.47661553+o(1))n.
\]
这些高度常数使用明确标注的公共因子区间作为输入。本文没有声称解决所有充分大的端点。

## 无条件主结果

1. 若存在例外，所有 $p\in(n/2,n]$ 都满足 $\delta_p=\pm1$ 且 $(L_n/p)^2\equiv1\pmod p$。
2. 对固定 $\varepsilon\in(0,1/5)$，充分大的不同 LCM 平台例外不能出现在 $n_1<n_2\le(6/5-\varepsilon)n_1$ 的区间内。
3. 正确的 CRT 目标为 $M_n=L_n/Q_n=L_{\lfloor n/3\rfloor}D_n$，而不是 $L_{\lfloor n/3\rfloor}$。在 $n=100$ 有 $D_n=42$。
4. 五记录论证在每个充分大的 $[X,1.26X]$ 内给出 $B(n)>\exp((0.1301-o(1))n)$ 的点，并给出等点之后的 $(8/7-o(1))n$ 下降界和首个等点的 $\exp(-(5/6+o(1))n)$ 下界。这不推出等点有限。
5. Gallai 偶度论证给出非齐次系统 $M_Ux=b_U$ 和 $\eta_n(p)=\chi_A(p)+\chi_B(p)$。齐次对照的秩下界是结构障碍，不是符号正性定理。GRH/RH 只列作条件性推论。

## 线性型收口与证据层级

设 $q_d=\sum_i(-i)^dC_i$、$Z_d=L_nI(t^dR_h)$。若顶带素数 $p\mid G$，则严格保持 $v_p(G)\le v_p(w)-1$。用两块求和和 Lucas 配对可得
\[
p^2\mid Z_d-(L_n/p)q_d,\qquad d=0,1.
\]
右块中 $v<j<p$ 的每一项同时含有 $\binom nj$ 和 $\binom{j+h}{h}$ 提供的两个 $p$ 因子。该证明是 Tier 1 代数收口。

五带参数 $(19,56,130)$ 的有限证书给出系数
\[
1,\quad 1/2,\quad-1/6,\quad1/12,\quad1/30.
\]
`verify_closure_constants.py` 只使用 `Fraction`、有理 atanh 级数、整数乘积二分和 Robbins 余项，输出
`Z_HEIGHT_UPPER_DECIMAL=0.476945492404`、`Q_HEIGHT_UPPER_DECIMAL=0.476615523294`，并报告两个证书 PASS。公共因子区间
\[
\gamma\in[0.46467230,0.46467310]
\]
来自独立 step-function 审计，脚本没有冒充重新证明它。因此高度结论属于明确条件输入下的 Tier 2 纸面收口。

## $R_{m,h}$ 周期步阶障碍

在 $n=7a,m=3a,h=a$ 时，合法公共因子的顶带指数精确为
\[
c_n(p)=\max\{0,\min(v_p(Q),v_p(L_n^2I),v_p(L_n^2P)-1)\}.
\]
$n=168$、$p=97,107$ 的估值三元组为 $(3,3,4)$，所以 $c_n(p)=3$。这反驳只依赖 $p/n$ 的普适周期步阶等号。若额外假设一般区间模式，则顶带贡献形式上为 $5/7$，但完整 $\gamma(3/7,1/7)$ 极限和 $E_\infty<0.50$ 都没有被证明。

## 有符号循环同余改写与多核 HNF 坍缩审计

将顶带同余改写为 $q_p=\varepsilon_p p$、$E=\prod_{p\in T_n}\varepsilon_p$，清分母后得到精确整数恒等式
\[
M_n\sum_{p\in T_n}\frac{\varepsilon_p}{p}-\frac{E}{P_n}=k\in\mathbb Z,
\qquad k\ne0,\quad (k,M_n)=1,
\]
等价于单标量 CRT 方程 $M_n s_\varepsilon\equiv1\pmod{P_n}$（循环同余与清分母的标准等价框架引自 Lagarias, arXiv:0712.3954）。精确整数多核 HNF 审计（`scripts/verify_hnf_multikernel.py`）表明，扫描的奇数双极点核生成的列格行列式恒等于 $P_n$，从而坍缩为完整 CRT 同余格 $\Lambda_n$；在假想例外 $Y_n\equiv1\pmod{P_n}$ 下，其短列退化为对角向量 $(1,1)$。

## 形式化、有限验证和开放边界

四个原创 Lean 4.36.0 模块（`Erdos317Part2.lean`、`Bridge.lean`、`Erdos317TopBandLCM.lean`、`Erdos317HighestPowerDisjoint.lean`，共 17 条公开定理）经 `lake env lean -E warning` 与 `leanchecker -v` 核验，零 `sorry`，仅依赖标准公理，审计日志见 `checks/audit.txt` 与 `lean/axioms.txt`。可移植复算入口 `scripts/run_v030_checks.py` 覆盖全部 12 项精确整数/有理数脚本（日志见 `checks/v030_verification.txt`）。`DEAD_ENDS.md` 汇总 $1/4$ 格障碍、错误桥接因子、假光滑 CRT 残数 $540/91875$、$k=3$ 双向锁、`0.63` 平台、多核 HNF 行列式坍缩以及条件性四阶/Vojta/ERH/Schanuel 边界。

AI 助手参与了文献筛选、脚本起草、Lean 策略辅助与文字整理。所有有限计算均采用确定性整数或有理数算术，所有 Lean 定理均经 Lean 4.36.0 内核验证。
