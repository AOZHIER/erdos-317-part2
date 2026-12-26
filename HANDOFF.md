# 第 317 题第二问 · 续写入口与时间轴

[首页](README.md) · [v0.3.1 英文 PDF](manuscript/Erdos317_Part2_v030_Structural_Obstructions.pdf) · [v0.3.1 中文总览](manuscript/Erdos317_Part2_v030_zh.md) · [v0.2.0 中文讲义 PDF](manuscript/Part2.pdf) · [审计台账](AUDIT.md) · [死胡同账本](DEAD_ENDS.md) · [本版 DOI 10.5281/zenodo.25652485](https://doi.org/10.5281/zenodo.25652485) · [时间戳回执](checks/v0.3.1_zenodo_timestamp_receipt.txt) · [Zenodo 版本系列](https://doi.org/10.5281/zenodo.25419344)

## 待解决的命题与当前最清晰缺口

令 $L_n=\operatorname{lcm}(1,\ldots,n)$。对正整数 $n$，若有一组 $\delta_k\in\{-1,0,1\}$ 使 $\sum_{k=1}^n\delta_k(L_n/k)=\pm1$，则称 $n$ 是例外。证明或否证例外只有有限个（等价于 [Formal Conjectures 317.lean](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/317.lean) 的第二问）。

**本版（v0.3.0-preprint）仍未解决所有充分大 $n$ 的全称严格性。** 经过 2026-12-23 至 2026-12-26 的系统反审，最清晰的核心缺口是：

1. 对每个充分大的 LCM 平台端点，证明至少一个顶带或最高素数幂局部组失败；等价地，对真实 $M_n=L_n/P_n$ 与顶带符号建立**确定性粗糙带号倒数反集中定理**：
   $$\left\|M_n\sum_{n/2<p\le n}\frac{\varepsilon_p}{p}\right\|\gg\exp(-(1/2-\delta)n)$$
   （例外会迫使左端等于 $1/P_n=\exp(-(1/2+o(1))n)$）。
2. 将真实 $M_n=L_{\lfloor n/3\rfloor}D_n$ 的精确素数幂估值签名 $v_r(M_n)=\lfloor\log_r n\rfloor$ 与任意人为 CRT 标签区分开（已排除单靠光滑性、一维 $R_{m,h}$ 核、普通多核 HNF 或无桥接因子的快捷路线，详见 [DEAD_ENDS.md](DEAD_ENDS.md)）。

## 时间轴

时间按 UTC 记录。新版本的公开时间与 DOI 以 GitHub Release 及 Zenodo 平台记录为准。

| 时间 (UTC) | 事件 | 可复查的材料 |
|---|---|---|
| 2026-12-19 13:17 | 原始预印本及 6 条 Lean 定理 | [a17d65d](https://github.com/AOZHIER/erdos-317-part2/commit/a17d65d) |
| 2026-12-19 13:40 | 确认单一作者袁奥并更新校验和 | [a22ed2e](https://github.com/AOZHIER/erdos-317-part2/commit/a22ed2e84860844d17fde9353413547d4cbecd33) |
| 2026-12-19 14:02:22 | 第一版公开发布 | [GitHub v0.1.0-preprint](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.1.0-preprint) |
| 2026-12-19 14:02:26 | 首版 Zenodo 归档创建 | [10.5281/zenodo.25419345](https://doi.org/10.5281/zenodo.25419345) |
| 2026-12-23 10:26–10:28 | 10 条 Lean 定理公理审计与 $200{,}000$ 区间证书复算通过 | [v0.2.0 审计](https://github.com/AOZHIER/erdos-317-part2/tree/v0.2.0-preprint/checks) |
| 2026-12-23 10:42:10 | 第二版公开发布 | [GitHub v0.2.0-preprint](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.2.0-preprint) |
| 2026-12-23 10:42:17 | Zenodo v0.2.0 归档创建（北京时间 18:42:17） | [10.5281/zenodo.25562241](https://doi.org/10.5281/zenodo.25562241) |
| 2026-12-26 08:34:17 | 整合原创增量至 v0.3.0-preprint：17 条原创 Lean 4.36.0 定理（全部 `leanchecker` 通过）、五记录短区间与端点下降定理、修正 CRT 桥接 $M_n=L_{\lfloor n/3\rfloor}D_n$、顶带 $p^2$ 线性型收口与纯有理 $(19,56,130)$ 证书、$R_{m,h}$ $n=168$ 尖峰反证、多核 HNF 行列式坍缩审计、12 项可移植精确复算脚本与死胡同账本 | [8954a62](https://github.com/AOZHIER/erdos-317-part2/commit/8954a628b33bb21542322d63b9ed9a6e2d09f9e6) · [Lean 审计](checks/audit.txt) · [Python 复算](checks/v030_verification.txt) · [DEAD_ENDS.md](DEAD_ENDS.md) |
| 2026-12-26 08:34:48 | 第三版公开发布（北京时间 16:34:48） | [GitHub v0.3.0-preprint](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.3.0-preprint) |
| 2026-12-26 08:34:53 | Zenodo v0.3.0 归档创建（北京时间 16:34:53） | [10.5281/zenodo.25651670](https://doi.org/10.5281/zenodo.25651670) · [记录与下载](https://zenodo.org/records/25651670) · [回执](checks/v0.3.0_zenodo_timestamp_receipt.txt) |
| 2026-12-26 09:06:34 | v0.3.1-preprint 严谨性与文献引用全面补强：消除全部悬空内部引用，将 $\det M_h\ne 0$、A/B 局部估值与 $\gamma$ 积分、五带同余（$k\ge 19$）、统一 $1/4$ 格障碍与 Gallai/Heath-Brown 互反分解全部自洽写入正文，新增 `verify_e317_mixed.py`（从零纯有理认证 $\gamma\in[0.46467230,0.46467308]$）与 `verify_e317_reciprocity.py`（共 14 项可移植脚本），核验全部 11 篇 arXiv 预印本及经典期刊卷期页码并更新 LaTeX/PDF 参考文献 | [c9835f5](https://github.com/AOZHIER/erdos-317-part2/commit/c9835f59121389cea509273813855bef03f122c8) · [自洽主证明](manuscript/Closure_LinearForm_And_Reciprocity.md) · [参考文献与出处](SOURCES.md) · [Python 复算](checks/v030_verification.txt) |
| 2026-12-26 09:06:53 | v0.3.1-preprint 公开发布（北京时间 17:06:53） | [GitHub v0.3.1-preprint](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.3.1-preprint) |
| 2026-12-26 09:07:38 | Zenodo v0.3.1 归档创建（北京时间 17:07:38） | [10.5281/zenodo.25652485](https://doi.org/10.5281/zenodo.25652485) · [记录与下载](https://zenodo.org/records/25652485) · [回执](checks/v0.3.1_zenodo_timestamp_receipt.txt) |

## 续写时的边界

- **Lean 4.36.0（17 条原创定理）**：全部位于 `Erdos317Part2.lean`（11 条）、`Bridge.lean`（4 条）、`Erdos317TopBandLCM.lean`（1 条）、`Erdos317HighestPowerDisjoint.lean`（1 条）。均不含第三方搬运代码，零 `sorry`，仅依赖标准公理，全部通过 `leanchecker -v`。
- **条件性输入与无条件定理严格分离**：`(19,56,130)` 高度常数依赖外部输入的 $\gamma\in[0.46467230,0.46467310]$ 与五带 Lucas 引理；GRH/RH/Vojta/Schanuel 均不进入无条件主结论。
- **有限验证**：`scripts/cover.csv` + `scripts/replay.py` 独立复算排除 $E\cap[1,200000]=\{1,2,3,4\}$；`scripts/run_v030_checks.py` 覆盖全部 12 项精确整数/有理数脚本。

请保留原作者和历史版本，新增结论分别标明纸笔证明、有限计算或 Lean 内核核验的范围。
