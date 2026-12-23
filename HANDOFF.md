# 第 317 题第二问 · 续写入口与时间轴

[首页](README.md) · [中文 PDF](manuscript/Part2.pdf) · [排版源文件](manuscript/Part2.typ) · [英文正文](manuscript/Erdos317_Part2_Sparsity_QR.md) · [英文 TeX](manuscript/Erdos317_Part2_Sparsity_QR.tex) · [本版 DOI](https://doi.org/10.5281/zenodo.25562241) · [Zenodo 版本系列](https://doi.org/10.5281/zenodo.25419344)

## 待解决的命题

令 $L_n=\operatorname{lcm}(1,\ldots,n)$。对正整数 $n$，若有一组 $\delta_k\in\{-1,0,1\}$ 使 $\sum_{k=1}^n\delta_k(L_n/k)=\pm1$，则称 $n$ 是例外。证明或否证例外只有有限个。这等价于[题库的第二问](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/317.lean)，不要求把阈值定为 5。

**可直接交给下一位研究者的任务**　先读讲义第 2–5 页和第 8 页。尝试从单个端点的必要条件排除所有充分大的例外，或提出能与已证间距界结合的新约束。一个充分条件是对每个充分大的 $n$ 找到素数 $n/2<p\le n$，使 $(L_n/p)^2\not\equiv1\pmod p$。这个充分条件仍未证明。若走其他路线，请写明首个新引理、完整假设、证明和未闭合的步骤。

## 时间轴

时间按 UTC 记录。表中的程序运行时间从 UTC+8 换算。新版本的公开时间以平台记录为准。

| 时间 | 事件 | 可复查的材料 |
|---|---|---|
| 2026-12-19 13:17 | 原始预印本及六条 Lean 定理 | [a17d65d](https://github.com/AOZHIER/erdos-317-part2/commit/a17d65d) |
| 2026-12-19 13:40 | 确认单一作者袁奥并更新校验和 | [a22ed2e](https://github.com/AOZHIER/erdos-317-part2/commit/a22ed2e84860844d17fde9353413547d4cbecd33) |
| 2026-12-19 14:02:22 | 首次发布 | [GitHub v0.1.0-preprint](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.1.0-preprint) |
| 2026-12-19 14:02:26 | 首版 Zenodo 记录创建 | [10.5281/zenodo.25419345](https://doi.org/10.5281/zenodo.25419345) |
| 2026-12-23 10:24 | 定位并修正独立公理检查文件开头的 UTF-8 BOM，统一换行符 | [检查文件](lean/Erdos317Part2AxiomCheck.lean) |
| 2026-12-23 10:26–10:28 | 十条定理公理审计和两个模块重放通过。区间证书独立复算到 200000 | [Lean 日志](checks/audit.txt) · [计算日志](checks/finite.txt) |
| 2026-12-23 10:41:28 | 补齐精确平台计数，推出例外倒数和收敛，订正密度说法并整理八页中文讲义 | [457b6cc](https://github.com/AOZHIER/erdos-317-part2/commit/457b6ccad1500f2ed22e40b06bce5f4259e0669c) |
| 2026-12-23 10:42:10 | 第二版公开发布 | [GitHub v0.2.0-preprint](https://github.com/AOZHIER/erdos-317-part2/releases/tag/v0.2.0-preprint) |
| 2026-12-23 10:42:17 | Zenodo 新版归档创建，北京时间 18:42:17 | [10.5281/zenodo.25562241](https://doi.org/10.5281/zenodo.25562241) · [记录与下载](https://zenodo.org/records/25562241) |

引用本版请用版本 DOI。Zenodo 的记录创建时间为 2026-12-23T10:42:17.537181Z。归档对应 [v0.2.0-preprint](https://github.com/AOZHIER/erdos-317-part2/tree/v0.2.0-preprint) 的 25 个文件。主分支在归档后补入实际 DOI、时间轴及相应校验和。后续版本发布前请更新引用元数据，避免沿用本版 DOI。

## 续写时的边界

- [Bridge.lean](lean/Bridge.lean) 的 Hit 以有理数等号为起点。clear_hit 清分母，top_hit 提取顶层条件，spacing_hit 证明不同平台的乘积界，second_hit 处理模 24 的第二层。[Audit.lean](lean/Audit.lean) 列出精确签名。
- 固定 $\varepsilon$ 的间距估计可以给 5.49 的系数。精确的 $1/\log(6/5)$ 与有界误差用到了[带余项的素数定理](https://arxiv.org/abs/2204.02588)。计数对象是平台。倒数和收敛仍允许无限稀疏序列。
- [区间证书](scripts/cover.csv) 每行给 $a,b,p,r$。整段共用 $L_a$，且 $p\le a\le b<2p$、$L_a\bmod p^2=pr$、$r^2\not\equiv1\pmod p$。用 [replay.py](scripts/replay.py) 独立检查。88 是弱筛的候选，取 $p=83$ 就能排除。
- 第 288 题仅在 $g=L_n/\operatorname{den}(H_n)=1$ 时直接给出相同的右端。若 $2\cdot3^j\le n<3^{j+1}$，则 $3\mid g$，故不能引用首版“密度为 1”的描述。证明见讲义第 7 页。

请保留原作者和历史版本，新增结论分别标明纸笔证明、有限计算或 Lean 内核核验的范围。
