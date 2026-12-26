# Erdős–Graham #317 第二问　五个连续最小值与取等端点两侧的限制

2026-12-24　续稿，供独立审阅。以下证明只用初等整除和素数定理，最后的短区间素数推论另列输入。未解部分是对所有充分大整数排除取等。

记 $L_n=\operatorname{lcm}(1,\ldots,n)$，
$$
 \mathcal A_n=\left\{\sum_{k\le n}\delta_k L_n/k:\delta_k\in\{-1,0,1\}\right\},
 \quad f(n)=L_n^{-1}\min(\mathcal A_n\cap\mathbb Z_{>0}),
 \quad B(n)=L_n f(n).
$$
整体变号允许只取正值。$f$ 单调不增，$B(n)$ 为正整数。记 $E=\{n:B(n)=1\}$。原题第二问等价于 $E$ 有限。主要结果如下。

* **区间定理。** 每个充分大的实数 $X$ 都有一个整数 $n\in[X,1.26X]$ 满足 $f(n)>\exp(-0.8699n)$。此处 $B(n)>\exp((0.1301-o(1))n)$。第 2 节独立证明。
* **取等端点的前后。** 若 $n\in E$，则下一个使 $f$ 严格变小的端点 $m$ 满足 $m/n\ge8/7-o(1)$。在某个平台第一次取等的 $n$，有 $f(n-1)\ge\exp(-(5/6+o(1))n)$。第 1 节给出含素数幂的精确不等式。
* **一个端点上的计数。** 对任何固定 $c<1177937/6010200$，任意长度 $e^{cn}$ 的实区间内只有 $O_c(1)$ 个不同的 $\mathcal A_n$ 元素。第 3 节给出可以继续增加带数的版本。

## 1　同一最高幂的比较

取 $n\le m<2n$，$R=L_m/L_n$，令
$$
 D(n,m)=L_n/L_{\lfloor m/2\rfloor}=\prod_{m/2<p^a\le n}p,\qquad a\ge1 .
$$
区间内同一素数最多一次。每个 $q=p^a$ 都是两个端点共同的最高 $p$ 幂，且 $q$ 只有一个倍数在各自范围内。因此对 $a_0\in\mathcal A_n,b_0\in\mathcal A_m$ 有
$$
 D(n,m)\mid a_0 b_0\big((R a_0)^2-b_0^2\big). \tag{1}
$$
确实，模 $p$ 后只有分母 $q$ 的项可能非零，在两个端点分别是 $0,\pm L_n/q$ 和 $0,\pm R L_n/q$。这里获得的是一个 $p$，不能按 $p^a$ 计算模数。取 $m=n$ 也成立。这延伸了 [iis:2612.00600 的式 (1)](https://isitsolved.com/journal/2612.00600/a-density-one-lower-bound-for-signed-sums-of-reciprocals)。

**三端点。** 若 $n<m<\ell<2n$ 均在 $E$，写
$$
 X_1=L_m/L_n,\quad Y_1=L_\ell/L_m,\quad U=L_n/L_{\lfloor\ell/2\rfloor},
 \quad V=L_{\lfloor\ell/2\rfloor}/L_{\lfloor m/2\rfloor}.
$$
则 $UV\mid X_1^2-1$ 且 $UX_1\mid Y_1^2-1$。由 $(m/2,m]$ 的三个互不相交的子区间可知 $U,V,X_1$ 两两互素且无平方因子。即使 $X_1$ 或 $Y_1$ 为 1，整除也成立，但不能对零取对数。若 $X_1>1$，已知的 $m/n\ge6/5-o(1)$ 直接来自 $UV<X_1^2$ 和素数定理。

**向后保持。** 若 $n\in E$ 且 $m>n$ 是下一次严格下降，令 $b_0=B(m)$。这个 $m$ 一定存在，因为 $f(t)\le1/t$。只需论 $m<2n$。由 $0<b_0<R$ 和 (1)，
$$
 D(n,m)\le b_0(R^2-b_0^2)\le\frac{2}{3\sqrt3}R^3.
$$
用 $\log L_t=t+o(t)$ 得 $n-m/2\le3(m-n)+o(n)$，即所述 $8/7$。因此对每个固定 $\varepsilon>0$，充分大的取等点 $n$ 满足
$f(k)=1/L_n$ 对 $n\le k\le(8/7-\varepsilon)n$ 成立。这里保持的是最小有理数值，允许 $L_k$ 改变。

**向前跳降。** 设 $n$ 是本平台第一个取等点。对 $n/2<k<n$ 必有 $f(k)>1/L_n$，否则 $L_k=L_n$ 且 $k$ 已取等。用 $a_0=B(k)$、$R=L_n/L_k$，(1) 给
$$
 D(k,n)\le a_0((Ra_0)^2-1)<a_0^3 R^2,
 \qquad f(k)^3>\frac{1}{L_{\lfloor n/2\rfloor} L_n^2}.
$$
最后一步完整消去了 $L_k$。取 $k=n-1$ 即得前述估计。因此此处 $f(n-1)/f(n)>(L_n/L_{\lfloor n/2\rfloor})^{1/3}$。这也可由同一端点的第二小分子下界推出。

## 2　联合五个下降记录

反设有任意大的 $X$ 使整个整数区间 $[N,M]=[\lceil X\rceil,\lfloor1.26X\rfloor]$ 上 $f(k)\le e^{-bk}$，其中 $b=8699/10000$。取 $n_0=N$，之后依次记下区间内 $f$ 严格下降的整数 $n_1,n_2,\ldots$。末尾补一个 $M+1$，它仅作为下一个位置，不取它的函数值。记 $w_i=-\log f(n_i)$，则
$$
 w_i\ge b(n_{i+1}-1),\qquad
 n_1\le (1/b+o(1))X.
$$
后者用 $w_0\le\log L_N$。$n_0$ 上的最小值允许来自更早的端点。

对每个实际位置 $m=n_i$，$i\ge1$，令 $T_j=L_m f(n_{i-j})$，$0\le j\le i$。通过补零，各 $T_j$ 都属于 $\mathcal A_m$，且为严格递增的正整数。可取代表，其分母至多为 $n_{i-j}$。一致地有
$$
 \log T_j\le m-b n_{i-j+1}+o(m). \tag{2}
$$
由 (1) 在同一位置的情形，$D(m,m)\le T_0T_1(T_1^2-T_0^2)<T_0 T_1^3$。所以
$$
 t=\frac{n_{i+1}}m\le\frac{7}{2b}-3+o(1)<r=\frac{51173}{50000}.
 \tag{3}
$$
这同样适用于 $n_{i+1}=M+1$。由于 $r^3/b<1.26$，按顺序推得 $n_1,\ldots,n_4$ 都是真实位置。

取 $i\ge4$，记
$$
 x=n_{i-1}/m,\quad y=n_{i-2}/n_{i-1},\quad z=n_{i-3}/n_{i-2},\quad
 \Delta=\prod_{j=0}^4 T_j\prod_{0\le j<k\le4}(T_k^2-T_j^2)>0 .
$$
有 $x,y,z\in[1/r,1]$，无需控制 $n_1/n_0$。取任一素数 $p>m/4$ 且 $p\le m$，对充分大 $m$ 有 $p^2>m$。将 $T_j$ 模 $p$ 后除以 $L_m/p$，可得分母至多为 $\lfloor n_{i-j}/p\rfloor$ 的三值和。记 $h$ 个零，非零平方类大小为 $c_\alpha$，则
$$
 v_p(\Delta)\ge h+2\binom h2+\sum_\alpha\binom{c_\alpha}2=h^2+\sum_\alpha\binom{c_\alpha}2 .
$$
顶带只有一个非零平方类，第二带至多三个，对应绝对值 $1/2,1,3/2$。只需下列互不重叠的区间。

|素数范围|必然限制|最低次数|
|---|---|---:|
|$(xm,m]$|至少四个零|16|
|$(xym,xm]$|至少三个零，其余至多一个非零平方类|10|
|$(m/2,xym]$|至多一个非零平方类|7|
|$(xm/2,m/2]$|四个旧值至多一个非零平方类|4|
|$(m/3,xm/2]$|五个值至多三个非零平方类|2|
|$(xm/3,m/3]$|四个旧值至多三个非零平方类|1|

例如第四行仅对四个旧值计数，取 $h=0,1,2,3,4$ 的 $h^2+\binom{4-h}2$ 最小为 4。最后一行若四个旧值都非零，必有两个平方相同。区间次序由 (3) 保证。素数定理对这些端点一致有效，因为所有端点均与 $m$ 同阶，允许短段的主项小于余项。

于是
$$
\begin{aligned}
 \frac{\log\Delta}{m}
 &\ge16(1-x)+10(x-xy)+7(xy-1/2)\\
 &\quad+2(1-x)+2(x/2-1/3)+(1-x)/3+o(1),\\
 \frac{\log\Delta}{m}
 &\le \frac1m\sum_{j=0}^4(2j+1)\log T_j
 \le25-b(t+3+5x+7xy+9xyz)+o(1).
\end{aligned}
$$
比较得
$$
 b(t+3)+(5b-22/3)x+(7b-3)xy+9bxyz\le65/6+o(1). \tag{4}
$$
左边随 $x,y,z$ 分别递增。对 $x$ 的系数下界为 $5b-22/3+(7b-3)/r+9b/r^2>0$。设 $u=51/50$。
- 在 $i=4$ 取 $x=y=z=1/r$ 给出 $t<u$。事实上将 $t=u$ 代入，左端减去 $65/6$ 等于 $98155670599329349/201008254972075500000>0$。
- 于是 $n_5\le(r^3u/b+o(1))X<1.26X$，必为实际下降点。
- 在 $i=5$ 可以取 $x=1/u,\ y=z=1/r$ 作下界。取 $t=1$ 时同一差为 $15982170901151/2003287085685000>0$，与 $t>1$ 矛盾。即使 $n_6=M+1$ 也成立。

定理得证。用单调性还可得到正下密度版本。固定 $\beta>b$，在 $[X,1.26X]$ 中取见证 $n$，则 $bn/\beta\le j\le n$ 都有 $f(j)>e^{-\beta j}$。令 $X=Y/1.26$，在 $[1,Y]$ 的比例下极限至少为 $(1-b/\beta)/1.26$。例如 $\beta=0.9$ 时至少为 $301/11340$。

## 3　单个端点上可达分子的短区间计数

令 $q_j$ 为分母截至 $j$ 的有符号三值和不同有理数值的个数，含零和负数。对任意固定 $J$，取
$$
 C_J=\sum_{j=1}^J\frac{1}{j(j+1)q_j}.
$$
若一个实区间中有 $k\ge2$ 个不同的可达分子 $a_1,\ldots,a_k$，则每个 $n/(j+1)<p\le n/j$ 在大 $n$ 时给出至多 $q_j$ 个模 $p$ 类。对 $\prod_{i<l}|a_i-a_l|$，由 Cauchy 不等式，该素数次数至少为 $(k^2/q_j-k)/2$。若区间长度为 $e^{cn}$，则
$$
 k(k-1)c\ge k^2(C_J+o(1))-k(J/(J+1)+o(1)).
$$
两个误差只来自固定带的素数定理，与 $k$ 无关。故 $c<C_J$ 即有 $k=O_{c,J}(1)$。这是 [Gallagher 大筛的计数思路，参见 Shao 定理 1.1](https://arxiv.org/pdf/1409.7160#page=1) 的直接应用。用 $S_0=\{0\},\ S_j=S_{j-1}+\{0,\pm1/j\}$ 得前七个 $q_j$ 为 $3,7,21,45,135,159,477$，即 $C_7=1177937/6010200$。计数界允许 $-1,0,1$ 同时出现。

## 4　例外计数的外部输入与验证范围

若每个充分大的 $[y-y^\theta,y]$ 含素数，$0<\theta<1$，则每个含例外的平台从首例 $a$ 起至多长 $O(a^\theta)$。取 $y=a+2a^\theta$ 即可。各平台首例由第 1 节最终按固定公比大于 1 增长，所以
$$
 \#(E\cap[1,X])=O(X^\theta),\qquad
 \sum_{n\in E,\ n\ge X}n^{-s}=O_s(X^{\theta-s})\quad(s>\theta).
$$
后式由前式分倍增区间求和。$\theta=0.525$ 可用 [Alweiss–Luo](https://arxiv.org/abs/1707.05437)，上述公开稿已有相同计数阶。若接受 [Runbo Li 预印本定理 3](https://arxiv.org/pdf/2610.18923#page=5)，可取 $\theta=0.52-c_0$，其中 $c_0>0$，因而 $s=0.52$ 时也收敛。第 1 至 3 节完全不使用此预印本。

**接续来源。** 以袁奥的本地 #317 预印本、账号 B 的指定延拓稿及多带笔记、主研究树的混合符号和逐点稿为起点。本文只用同余的必要性。实际发布版与本地独立仓库的提交不同，本续稿不更改旧版本署名或校验清单。未主张文献优先权。

**验证。** [`scripts/verify_317.py`](../scripts/verify_317.py) 以精确分数、穷举与 SymPy 验算表格、关键常数、行列式及有限对照。`PASS_TIER_3` 仅覆盖这些有限测试。未在本机复算公开稿的十亿端点，未形式化这里的渐近论证。在仓库根目录运行：

~~~sh
python -B scripts/verify_317.py
~~~

距离原题尚缺单个端点的排除。特别地，第 2 节允许一次急剧下降后很长时间维持同一最小值，第 1 节正好要求取等后如此。不能将二者合并为有限性证明。

## 参考文献

- P. X. Gallagher (1971), *A larger sieve*, Acta Arith. 18 (1971), no. 1, 77–81.
- X. Shao (2014), *Polynomial values modulo primes on average and sharpness of the larger sieve*, [arXiv:1409.7160](https://arxiv.org/abs/1409.7160).
- R. Alweiss and S. Luo (2017), *Bounded gaps between primes in short intervals*, [arXiv:1707.05437](https://arxiv.org/abs/1707.05437).
- R. Li (2026), *Large value estimates for Dirichlet polynomials and trilinear sums over short intervals*, [arXiv:2610.18923](https://arxiv.org/abs/2610.18923)（仅作为第 4 节可选外部输入；第 1–3 节不依赖此预印本）.
- 外部公开注记 `iis:2612.00600`（[isitsolved.com/journal/2612.00600](https://isitsolved.com/journal/2612.00600/a-density-one-lower-bound-for-signed-sums-of-reciprocals)），第 1 节式 (1) 显式注明对其单素数比较式的素数幂推广。
