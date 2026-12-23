#set document(title: "Erdős–Graham 第 317 题 · Part 2｜带符号调和和的严格下界", author: "根据袁奥（Ao Yuan）预印本整理")
#let ink = rgb("#152f46")
#let blue = rgb("#006c69")
#let pale = rgb("#ecf6f4")
#let rust = rgb("#9c4321")
#let muted = rgb("#496377")
#let face = ("Libertinus Serif","Microsoft YaHei")
#set page(paper:"a4",margin:(x:21mm,top:23mm,bottom:22mm),
 header:context [
  #set text(font:face, size:9pt,fill:blue)
  ERDŐS–GRAHAM　/　317　/　PART 2 #h(1fr) 数论研读　·　带符号调和和
  #v(-4pt)
  #line(length:100%,stroke:0.65pt+blue)
 ],footer:context [
  #set text(font:face,size:9pt,fill:muted)
  中文学习讲义　 /　2026.12.23 #h(1fr) #counter(page).display("1 / 1",both:true)
 ])
#set text(font:("Libertinus Serif","SimSun"),size:12.4pt,lang:"zh",fill:ink)
#set par(justify:true,leading:0.95em,spacing:1.04em)
#show math.equation.where(block:true):set block(above:1.04em,below:1.04em)
#show heading:set text(font:face,size:18pt,fill:ink,weight:"bold")
#show link:set text(fill:blue)
#let start(i,t) = {pagebreak();text(font:face,size:10pt,fill:blue,weight:"bold",i);v(-3pt);heading(t);v(2pt)}
#let sub(t)=block(above:1.25em,below:0.8em,text(font:face,fill:blue,weight:"bold",size:12.5pt,t))
#let boxnote(t,b,alert:false)=block(width:100%,inset:11pt,fill:if alert {rgb("#fcf2e9")} else {pale},stroke:(left:2pt+(if alert {rust} else {blue})),[
  #text(font:face,weight:"bold",fill:if alert {rust} else {blue})[#t]　#b
])
#let tab(cols,..items)=block(width:100%,[
  #set text(size:10.8pt)
  #set par(leading:0.6em)
  #table(columns:cols,inset:(x:7pt,y:7pt),stroke:none,align:left+horizon,
  fill:(_,y)=> if y==0 {ink} else if calc.odd(y) {pale} else {rgb("#f7f9fb")},
  ..items.pos().enumerate().map(((i,it))=>if i < cols.len(){text(font:face,fill:white,it)}else{it}))
])
#text(font:face,fill:blue,size:11pt,weight:"bold")[01　/　问题与结论]
#v(4pt)
#heading[带符号调和和能小到哪一步？]
#text(size:10.5pt,fill:muted)[原稿　袁奥（Ao Yuan） · 预印本 v0.1.0　｜　中文研读与补证版]
#v(5pt)
设 $n$ 是正整数。每个倒数 $1/k$ 可以取正号、取负号或直接舍去。记
$ L_n = "lcm"(1,2,…,n), quad S_n = sum_(k=1)^n δ_k/k, quad δ_k in {−1,0,1}. $
#boxnote[第二问][是否存在一个整数 $N$，使得每个 $n ≥ N$、每一种系数选择，只要 $S_n ≠ 0$，就有 $abs(S_n)>1/L_n$？]
#sub[把问题变成整数等式]
因为 $k ∣ L_n$，清去分母得到整数 $A_n=L_n S_n=sum_(k=1)^n δ_k (L_n/k)$。非零整数的绝对值至少是 1，所以非严格下界自动成立。严格下界恰好在以下情形失败：
$ A_n = ±1. $
若存在一组系数使这个等式成立，就称 $n$ 是一个#text(fill:blue,weight:"bold")[例外]。所有系数同时变号可以交换两个符号。即使系数不全为零，和也可能是零，例如 $1/2-1/3-1/6=0$，因此题目明确排除了零和。
#sub[四个可以手算的例外]
#tab((0.55fr,0.7fr,2.5fr,1.05fr),[$n$],[$L_n$],[取非零的项],[和的值],
 [1],[1],[$1$],[$1$],[2],[2],[$1/2$],[$1/2$],
 [3],[6],[$1/2-1/3$],[$1/6$],[4],[12],[$1/3-1/4$],[$1/12$])
#boxnote(alert:true)[核验结论][在 $1 ≤ n ≤ 200000$ 内，例外恰为 $1,2,3,4$。一般情形已证明例外所在的不同最小公倍数平台至多有对数多个。能否证明例外总共只有有限个，仍待解决。]
#sub[如何使用这份讲义]
#text(size:11pt,fill:muted)[阅读顺序　先读第 2 页的同余，再读第 3–4 页的计数证明。第 5–6 页比较两类筛法，第 7 页订正与第 288 题的联系，第 8 页列出核验范围和参考资料。]

#start("02　/　局部算术","一个素数怎样排除全部系数选择")
若素数 $p$ 落在 $n/2 < p ≤ n$，就叫它顶层素数。这个范围的好处在于，分母 $1,…,n$ 中只有 $p$ 自己是 $p$ 的倍数。
#boxnote[顶层引理][若一组系数使 $A_n=±1$，那么对每个顶层素数 $p$，都有
$ δ_p in {−1,1}, quad (L_n/p)^2 equiv 1 quad ("mod" p). $]
#sub[证明　先消去无关项，再消去符号]
取任意 $k≠p$，其中 $1≤k≤n$。由于 $p∣L_n=k(L_n/k)$ 且 $p∤k$，素数的整除性质给出 $p∣L_n/k$。因此把整个整数等式模 $p$ 化简后，只剩
$ δ_p (L_n/p) equiv ±1 quad ("mod" p). $
右边不为零，所以 $δ_p≠0$。允许的取值只剩 $±1$。两边平方就同时消去了系数的符号和右边的符号。此证明也覆盖 $p=2$。
#sub[例一　为什么从 5 开始就有障碍]
$n=5$ 时，$L_5=60$。等式左边为
$ 60δ_1 + 30δ_2 + 20δ_3 + 15δ_4 + 12δ_5. $
模 5 后可取的余数只有 $0,2,3$，而 $±1$ 对应 $1,4$。五个系数无论怎样选都不能取到等号。添上 $1/6$ 后，$L_6$ 仍为 60，新项 $10δ_6$ 模 5 也消失，同一证明仍然有效。
#sub[例二　为什么不能随便挑一个素数]
$n=8$ 时，$L_8=840$。选 $p=7$ 得 $120 equiv 1$（模 7），看不出矛盾。改取 $p=5$，则 $168 equiv 3$（模 5），而 $3^2 equiv 4$（模 5），立即排除等号。
#boxnote[注意量词][例外必须通过每一个顶层素数的检验。只要找出一个不通过的素数，整个 $n$ 就被排除。即使所有顶层素数都通过，也不能据此断言存在系数解。]
#sub[留给自己的问题]
把 $n=8$ 换成 $n=9$。这时哪个素数可以排除等号？先计算 $L_9$，再与第 6 页的区间表对照。

再想一步，若 $2p=n$，证明的哪一步会失效？此时除了分母 $p$，分母 $2p$ 也可以贡献非零项。第 5 页会保留这两个系数，再看能得到什么。

#start("03　/　从一个端点到两个端点","两个例外为什么不能靠得太近")
把 $L_n$ 取同一个值的最大连续整数区间称为一个#text(fill:blue)[平台]。例如 $L_9=L_10=2520$，而 $L_11=27720$。每逢一个素数幂 $q^j$，最小公倍数中 $q$ 的指数恰好增加 1，平台就在这里更换。
#boxnote[间距定理][任取固定 $0<ε<1/5$。当 $n$ 充分大时，若 $n<m$ 是两个例外且 $L_n≠L_m$，则 $m>(6/5-ε)n$。]
#sub[第一步　让两次同余共用一个素数]
因为 $L_n∣L_m$，令 $M=L_m/L_n≥2$。只取两个顶层区间的交集，定义
$ cal(P)={p " 为素数" ∣ m/2<p≤n}, quad P=product_(p in cal(P)) p. $
对每个这样的 $p$，在 $n$ 处和 $m$ 处各使用一次顶层引理。两组系数可以完全不同，因为符号已经消掉：
$ 1 equiv (L_m/p)^2 = M^2 (L_n/p)^2 equiv M^2 quad ("mod" p). $
不同素数两两互素，因而 $P∣M^2-1$。又因 $M≥2$，得到
$ P ≤ M^2-1 < M^2. $
若两个端点在同一平台上，$M=1$，所有素数都整除零，这一步就失效了。
#block(width:100%,fill:pale,inset:8pt,[
  #set text(size:10.4pt)
  #grid(columns:(18%,20%,41%,21%),rows:(15pt,15pt,15pt),align:center+horizon,
   [示意图],[$(n/2,m/2]$],[共享区间　$(m/2,n]$],[$(n,m]$],
   [较小端点],rect(width:100%,height:9pt,fill:rgb("#a3c9ce"),stroke:none),rect(width:100%,height:9pt,fill:blue,stroke:none),[],
   [较大端点],[],rect(width:100%,height:9pt,fill:blue,stroke:none),rect(width:100%,height:9pt,fill:rgb("#a3c9ce"),stroke:none))
])
#sub[第二步　比较两边的对数]
以下 $log$ 均指自然对数。记 $ψ(x)=sum_(q^j≤x) log q$，其中 $q$ 取素数，$j≥1$。只算一次幂得到 $θ(x)=sum_(q≤x)log q$。按每个素数的最高幂分解，$ψ(n)=log L_n$。
假设 $m=(1+t)n$ 且 $0<t≤1/5-ε$。由素数定理，$ψ(x)$ 和 $θ(x)$ 均为 $x+o(x)$。各自的自变量都在 $[n/2,2n]$ 内，故下列误差对 $t$ 一致：
$ log P=θ(n)-θ(m/2)=((1-t)/2+o(1))n, $
$ 2log M=2ψ(m)-2ψ(n)=(2t+o(1))n. $
两主项的系数之差为 $(1-5t)/2≥5ε/2$。于是 $n$ 足够大时 $log P>2log M$，与第一步矛盾。临界比例 $6/5$ 正是解 $(1-t)/2=2t$ 后得到的 $1+t$。

#start("04　/　原稿补证","怎样保住精确的对数系数")
设 $B(X)$ 为 $n≤X$ 的例外所占的不同平台数。每个平台只选最早的例外，依次记为 $n_1<n_2<…$。若总共只有有限个，下述上界自动成立。
#boxnote[计数定理][$ B(X) ≤ (log X)/(log(6/5))+O(1) ≤ 5.49 log X+O(1). $]
#sub[为什么固定一个 ε 还不够]
第 3 页给出 $B(X)≤log X \/ log(6/5-ε)+O_ε(1)$。选足够小的固定 $ε$ 可以得到 5.49，因为 $1/log(6/5)≈5.484815$。但常数项依赖 $ε$，不能直接让 $ε$ 趋于零来取得上框中的第一条界。
#sub[补证　把单步误差控制到可以求和]
使用带余项的素数定理（见第 8 页）。对充分大的 $x$，
$ ψ(x)=x+O(x/(log x)^2), quad θ(x)=x+O(x/(log x)^2). $
第二式也可由第一式推出。对 $j≥2$，每一层至多有 $sqrt(x)$ 项，每项至多 $log x$，共 $O(log x)$ 层，故两函数差为 $O(sqrt(x) log^2 x)$。
令 $n=n_i$、$m=n_(i+1)$。若 $m≤2n$，把余项代入 $log P<2log M$ 得
$ n-m/2 < 2(m-n)+O(n/log^2 n). $
移项整理，有某个与 $i$ 无关的常数 $C>0$ 使 $m/n≥6/5-C/(log n)^2$。若 $m>2n$，这个下界直接成立。对充分大的 $n$，右端大于 1，取对数并用中值定理得到
$ log n_(i+1)-log n_i ≥ log(6/5)-C/(log n_i)^2. $
再用第 3 页的结论，取 $ε=1/10$，则从某个固定下标 $i_0$ 开始，$n_(i+1)>1.1n_i$。所以 $log n_i ≥ log n_(i_0)+(i-i_0)log(1.1)$，总误差受收敛级数 $sum_i 1/i^2$ 的常数倍控制。从 $i_0$ 加到 $r-1$ 得
$ log n_r ≥ (r-i_0)log(6/5)-O(1). $
取 $r=B(X)$，由 $n_r≤X$ 得证。有限个初始平台只改变常数项。
#boxnote(alert:true)[结论边界][这里计数的是平台。即使每个例外平台只含一个例外，几何增长的无限序列也符合此界，所以仍不能推出第二问。]


#start("05　/　二次互反律","只问是不是平方，还能得到什么")
对奇素数 $p$，记 $χ_p (a)$ 为勒让德符号。若 $p∣a$，它等于 0。否则，$a$ 模 $p$ 是平方时取 $+1$，不是平方时取 $-1$。它对乘法保持乘积。下文设 $n≥10$ 是例外。
#sub[第一层　逐个检查顶层素数]
对于 $p equiv 1$（模 4）的顶层素数，$χ_p (-1)=1$。第 2 页已证明 $(L_n/p)^2 equiv 1$（模 $p$）。因为模素数构成域，平方等于 1 的元素只能是 $±1$，两者都是平方。因此
$ χ_p (L_n/p)=1. $
反过来，平方剩余不一定是 $±1$。比如模 13 的 4 是平方，却满足 $4^2 equiv 3$。这是本页的检验弱于顶层引理的原因。
#sub[合并检查　内部因子为何成对消失]
令 $T$ 为上述所有模 4 余 1 的顶层素数的集合，$D=product_(p in T) p$，$R=L_n/D$。由于每个 $p in T$ 在 $L_n$ 中恰出现一次，$R$ 与 $D$ 互素。对 $p in T$ 写成 $L_n/p=R product_(q in T without {p}) q$，再把逐点等式相乘：
$ 1 = product_(p in T) χ_p (R) dot product_(p,q in T, p<q) χ_p (q)χ_q (p). $
二次互反律给出 $χ_p (q)χ_q (p)=1$，因为两素数都模 4 余 1。故雅可比符号 $J(R,D):=product_(p in T)χ_p (R)=1$。空积约定为 1。原稿用 $S_1=D$、$N_"top" S_3=R$，这里把分子合并。删去 $R$ 的平方因子不改变结论。

具体地，对每个不在 $T$ 的素数 $q≤n$，设 $e_q$ 为满足 $q^j≤n$ 的最大整数 $j$。令 $R_0$ 为其中 $e_q$ 为奇数的素数之积。则 $R/R_0$ 为与 $D$ 互素的完全平方数，所以 $J(R_0,D)=J(R,D)$。
#sub[第二层　分母中出现两个倍数]
若 $2p≤n<3p$ 且素数 $p equiv 1$（模 24），分母中只有 $p,2p$ 含因子 $p$。把整数等式乘 2，模 $p$ 化简后得到
$ c(L_n/p) equiv ±2 quad ("mod" p), quad c=2δ_p+δ_(2p). $
由于 $p>3$，右边非零，故 $c in {±1,±2,±3}$。由 $p equiv 1$（模 8）得 $χ_p (-1)=χ_p (2)=1$。又由二次互反律及 $p equiv 1$（模 3）得 $χ_p (3)=χ_3 (p)=1$。所以 $χ_p (c)=χ_p (±2)=1$，再次推出 $χ_p (L_n/p)=1$。

#start("06　/　有限范围核验","怎样用一行记录检查一整段")
#boxnote[可复算的有限结论][在 $1≤n≤200000$ 中，等号恰好在 $1,2,3,4$ 可以取得。前四个见第 1 页，其余 199996 个整数由 18117 个区间覆盖。]
#sub[一行记录的四个数]
取平台与 $[5,200000]$ 的交集 $[a,b]$。记录一个素数 $p$ 和余数 $r$，满足
$ p≤a≤b<2p, quad r equiv L_a/p quad ("mod" p), quad r^2 equiv.not 1 quad ("mod" p). $
这样每个 $n in [a,b]$ 都满足 $L_n=L_a$，且 $p$ 始终在顶层。第 2 页的引理就排除了这一整段。下面摘录附表中的几行，最后一列供心算核对。
#tab((1.5fr,0.8fr,0.8fr,1.5fr),[区间 $[a,b]$],[素数 $p$],[余数 $r$],[$r^2 " mod " p$],
 [5–6],[5],[2],[4],[7],[7],[4],[2],[8],[5],[3],[4],[9–10],[7],[3],[2],
 [11–12],[7],[5],[4],[13–15],[13],[4],[3],[83–88],[83],[71],[61])
#sub[为什么 88 容易被误读]
$n=88$ 时，第 5 页的 $T={53,61,73}$。三个勒让德符号都等于 1，所以逐点检验没有排除它。可是 $83$ 也在顶层，且 $L_88/83 equiv 71$（模 83），$71^2 equiv 61$（模 83）。因此 88 没有等号解。
#sub[复算原稿中的三个数字]
在 $10≤n≤2000$ 的 1991 个整数里，只有 $10,11,12$ 的 $T$ 为空。其余 1988 个中，单个雅可比符号等于 $-1$ 的有 966 个，约占 48.6%。逐点检查在 $89≤n≤2000$ 没有留下任何候选。合并后若出现偶数个负号，乘积仍为正，因此合并检验可能漏掉逐点检验能排除的情形。

#text(size:10.5pt,fill:muted)[复核方法　生成程序按素数幂更新最小公倍数。独立程序用试除法重建全部跳点，逐行检查覆盖、素性和 $L_a " mod " p^2=p r$。所用整数均为任意精度。]

#start("07　/　与第 288 题的联系","相同的同余，额外的条件")
考虑第 288 题的一个特例。设 $n,c≥1$ 为整数，且
$ H_n + 1/c + 1/(c+1) in ZZ, quad H_n=sum_(k=1)^n 1/k=U/Q, $
其中 $U,Q$ 互素，$Q>0$。令 $g=L_n/Q$，这是整数，因为 $L_n H_n$ 是整数。
#sub[从两个连续倒数推出同余]
两个倒数之和为 $(2c+1)/(c(c+1))$。分子分别与 $c$、$c+1$ 互素，故此分数已约分。两个既约分数相加得到整数，它们的正分母必相同。因此 $Q=c(c+1)$，并且 $U equiv -(2c+1)$（模 $Q$）。

对顶层素数 $p$，把 $L_n H_n$ 模 $p$ 化简，只有分母 $p$ 的项留下。于是
$ g U = L_n H_n equiv L_n/p equiv.not 0 quad ("mod" p). $
这里 $p$ 在 $L_n$ 中恰好出现一次。所以 $p∤g$ 且 $p∣Q$，从而 $U^2 equiv (2c+1)^2 = 4Q+1 equiv 1$（模 $p$）。这就证明
$ (L_n/p)^2 equiv g^2 quad ("mod" p). $
#boxnote[两题的交点][当 $g=1$ 时，所得同余与第 317 题的顶层条件相同。两道题只共用这条必要条件，不能在两种原方程之间直接转移解。]
#sub[更正　为什么不能称 g = 1 具有自然密度 1]
取任意正整数 $j$，记 $u=3^j$。若 $2u≤n<3u$，则 $L_n$ 中 3 的最高幂为 $u$。在 $L_n H_n$ 中，除分母 $u,2u$ 外，各项都被 3 整除。剩下的两项相加为
$ L_n/u + L_n/(2u) = 3 dot L_n/(2u). $
所以 $3∣L_n H_n$，进而 $3∣g$，因为 $g=gcd(L_n,L_n H_n)$。在前 $3u-1$ 个正整数中，仅这一个区间就有 $u$ 个满足 $g≠1$。沿 $j$ 趋于无穷，这个比例下界趋于 $1/3$，足以否定原稿的密度描述。

#text(size:10.5pt,fill:muted)[这个反证考察所有正整数 $n$。它没有计算 $g=1$ 的实际密度，也没有假设第 288 题的方程有无穷多个解。]

#start("08　/　核验与延伸","哪些步骤已经通过检查")
#tab((1.05fr,2.7fr),[证据类型],[覆盖的内容],
 [Lean 4.36.0],[原有 6 条核心定理与新增 4 条定理的声明、公理依赖和两个模块的内核重放均在本机通过。],
 [纸笔证明],[顶层与第二层的推导、全局雅可比消去、素数定理的应用、计数余项和第 288 题的更正。部分步骤与 Lean 重叠。],
 [精确计算],[原脚本的折半枚举和符号统计、扩展到 20 万的区间证书与独立复算。表格没有逐行交给 Lean。],
 [未证命题],[存在统一阈值 $N$，使一切 $n≥N$ 和一切非零带符号调和和均满足严格下界。])
#sub[怎样阅读随附的 Lean 证明]
原文件的顶层引理以“其他项都被 $p$ 整除”为前提，间距矛盾也以大小比较为前提。新增文件从有理数等号出发，按以下顺序补上算术步骤。

#text(size:10.4pt)[#raw("clear_hit")　把等号化为整数和等于 $1$ 或 $-1$。\
#raw("top_hit")　从顶层区间自动推出整除条件和平方同余。\
#raw("spacing_hit")　对不同平台的两个例外推出 $P<M^2$，见第 3 页。\
#raw("second_hit")　从两个倍数的范围推出第二层勒让德符号等于 1。]
#sub[再推一步　例外整数的倒数和收敛]
第 4 页的余项说明，对足够大的 $x$，区间 $(x,x+K x/(log x)^2]$ 含素数，只需取固定的 $K$ 足够大，使区间长度超过 $θ$ 在两端的误差绝对值之和。于是从平台首个例外 $n_i$ 到所在平台末尾至多有 $O(n_i/(log n_i)^2)$ 个整数。每项倒数至多 $1/n_i$，该平台贡献至多 $O(1/(log n_i)^2)$。第 4 页已证明这些上界可求和。这仍允许无穷多例外。
#boxnote(alert:true)[复现说明][原版公理检查文件带有 UTF-8 字节序标记，在本机的 Lean 4.36.0 中导入失败。核验副本去掉标记并统一换行符，原有六条证明的源码保持不变。]
#sub[原始材料和参考文献]
#text(size:10.3pt)[
#link("https://github.com/AOZHIER/erdos-317-part2/tree/a22ed2e84860844d17fde9353413547d4cbecd33")[袁奥，2026 年 12 月 19 日预印本及配套程序]　原始版本 a22ed2e。\
#link("https://www.erdosproblems.com/317")[Erdős Problems 317]　·　#link("https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/317.lean")[Formal Conjectures 题库]　第二问对应 #raw("variants.claim2")。\
#link("https://arxiv.org/abs/2204.02588")[A. Fiori, H. Kadiri, J. Swidinsky, #emph[Sharper bounds for the Chebyshev function $ψ(x)$].] 第 4 页只使用其无条件余项比 $x/(log x)^2$ 更小这一推论。
]