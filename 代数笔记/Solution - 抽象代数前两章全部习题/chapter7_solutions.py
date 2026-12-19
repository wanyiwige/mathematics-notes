"""第七章逐题解答。证明为本册补写；原文依据由生成器定位。"""
DATA={}
def add(n,title,idea,proof,hint,refs):
    DATA[n]=dict(title=title,idea=idea,proof=proof.strip(),hint=hint,refs=refs)

add(1,'素数次扩张的生成元','在中间域链上使用次数乘法公式。',r'''
由$\alpha\notin F$，$[F(\alpha):F]>1$。另一方面，
\[
p=[K:F]=[K:F(\alpha)][F(\alpha):F].
\]
两个因子都是正整数，故$[F(\alpha):F]=p$且$[K:F(\alpha)]=1$，即$K=F(\alpha)$。
''','先排除中间域次数为1的可能。','c7tower,c7simpledeg')
add(2,'元素次数整除扩张次数','将元素次数写成单扩张的次数。',r'''
$\alpha$的极小多项式次数为$n$，故$[F(\alpha):F]=n$。次数乘法公式给出
\[
[K:F]=[K:F(\alpha)]n,
\]
其中$[K:F(\alpha)]$为正整数，所以$n\mid[K:F]$。
''','元素次数与扩张次数通过极小多项式联系。','c7simpledeg,c7tower')
add(3,'复合域与生成子域','分别验证两边包含同一组生成元；第三问判定两个子域的并何时为域。',r'''
\begin{enumerate}[label=(\roman*)]
\item $F(S\cup T)$包含$F(S)=L$与$F(T)=M$，故$LM\subseteq F(S\cup T)$。反之，$LM$包含$F,S,T$，故$F(S\cup T)\subseteq LM$。这里实际只需$F\subseteq L\cap M$。
\item 这里$F$为$L,M$的公共子域。$M(S)$包含$M$与$F(S)=L$，故$LM\subseteq M(S)$；而$LM$包含$M$与$S$，故$M(S)\subseteq LM$。
\item 定义已给出$LM\supseteq L\cup M$。若$L\subseteq M$或$M\subseteq L$，较大的域就是$LM$，等号成立。

反之，若两个域互不包含，取$a\in L\setminus M$、$b\in M\setminus L$。假如$L\cup M$为域，则$a+b\in L\cup M$。若$a+b\in L$，则$b=(a+b)-a\in L$；若$a+b\in M$，则$a=(a+b)-b\in M$，均矛盾。因此等号成立当且仅当两个域之一包含另一个。
\end{enumerate}
''','复合域由最小性定义，并集通常不是域。','c7generated')
add(4,'奇次元素与平方','在$F(u^2)\subseteq F(u)$之间利用一个二次方程。',r'''
记$n=[F(u):F]$，则$n$为奇数。$u^2\in F(u)$是代数元，而$u$满足$F(u^2)$上的方程$X^2-u^2=0$，所以
\[
[F(u):F(u^2)]\le2,\qquad
n=[F(u):F(u^2)][F(u^2):F].
\]
第一个因子同时是奇数，故只能为1。因此$F(u)=F(u^2)$，且$u^2$的次数仍为$n$。
''','次数至多为2与次数为奇数须同时使用。','c7tower,c7simpledeg')
add(5,'二项式不可约性的必要条件','将低次二项式的因式分解代入高次式。',r'''
写$n=km$。若$X^m-a=g(X)h(X)$，其中$g,h\in F[X]$次数均为正，则
\[
X^n-a=g(X^k)h(X^k).
\]
右边两个因子的次数分别为$k\deg g$与$k\deg h$，仍为正，违反$X^n-a$不可约。故$X^m-a$不可约。
''','代入后须检查因子仍为非常数。','c4ufd')
add(6,'两个具体扩张的基','先确定逐次扩张的次数，再用乘积基。',r'''
\begin{enumerate}[label=(\roman*)]
\item $X^2-2$在$\Q$上不可约。若$\sqrt3=a+b\sqrt2$，$a,b\in\Q$，平方并比较$1,\sqrt2$的系数，得
\[
3=a^2+2b^2,\qquad 2ab=0.
\]
若$b=0$，则$a^2=3$；若$a=0$，则$b^2=3/2$，均不可能为有理数的平方（考察素因子3的指数）。故$\sqrt3\notin\Q(\sqrt2)$。两个逐次扩张均为二次，乘积基为
\[
1,\quad\sqrt2,\quad\sqrt3,\quad\sqrt6.
\]
\item 置$i=\sqrt{-1}$。因$\omega=(-1+i\sqrt3)/2$，所求域就是$\Q(\sqrt3,i)$。$\Q(\sqrt3)\subset\R$，故$i$不在其中，$[\Q(\sqrt3,i):\Q(\sqrt3)]=2$。又$[\Q(\sqrt3):\Q]=2$，故一组基为
\[
1,\quad\sqrt3,\quad i,\quad i\sqrt3.
\]
乘积基的线性无关性和生成性均由次数乘法公式证明中的基构造保证。
\end{enumerate}
''','生成元个数不能直接代替扩张次数。','c7tower,c7simpledeg')
add(7,'两个二次域不同构','有理数域同构必须把$i$送到$X^2+1$的根。',r'''
若存在$\Q$同构$\sigma:\Q(i)\longrightarrow\Q(\sqrt2)$，则
\[
\sigma(i)^2=\sigma(i^2)=\sigma(-1)=-1.
\]
但$\Q(\sqrt2)\subseteq\R$，实数的平方非负，矛盾。因此这样的同构不存在。
''','扩张次数相同只是同构的必要条件。','c7rootiso')
add(8,'复合域次数与代数性','用两组基的乘积张成一个有限维子环，再证明它是域。',r'''
\begin{enumerate}[label=(\roman*)]
\item 若$LM/F$有限，其子空间$L,M$在$F$上均有限维。

反之，设$u_1,\ldots,u_m$与$v_1,\ldots,v_n$分别为$L/F,M/F$的基。令
\[
V=\sum_{i=1}^m\sum_{j=1}^n F u_i v_j\subseteq K.
\]
基的乘法展开表明$V$对加法和乘法封闭，并包含$1,L,M$。对$0\ne a\in V$，映射$V\to V$，$z\mapsto az$为单射，因$V$有限维而为满射；故$ab=1$对某个$b\in V$成立。于是$V$是域，且$V=LM$，从而$LM/F$有限。
\item 在(i)的有限情形，$mn$个乘积张成$LM$，故$[LM:F]\le mn$。

若次数允许为无限基数，结论仍成立，补充说明如下。若$L,M$均为代数扩张，两组基的有限乘积线性组合组成子环$V$；每个$0\ne a\in V$在$F$上代数，其极小多项式的常数项非零，由该方程可将$a^{-1}$写成$a$的多项式，故$V$为域，仍有乘积张成证明。

若其中一个域（设为$L$）含超越元$t$，记$m=[L:F],n=[M:F]$为基数。$m$无限，且$m\ge|F|$：$F$无限时，$\{1/(t-a):a\in F\}$在$F$上线性无关，因为任一有限线性关系乘以$\prod(t-a)$、再分别代入各$a$，便使每个系数为零；$F$有限时此不等式由$m$无限直接成立。令$\kappa=\max(m,n)$。按基的有限线性组合计数，$|L|,|M|\le\kappa$；$LM$的每个元素为有限多个$L\cup M$中元素的有理式，所以$|LM|\le\kappa$。故$[LM:F]\le\kappa=mn$，得到无限次数下的解释。
\item 设$m,n$有限且互素。由塔式，$m,n$均整除$[LM:F]$，故$mn\mid[LM:F]$。结合(ii)，得$[LM:F]=mn$。
\item 任一$z\in LM$都是有限多个$L\cup M$中元素的有理式。这些元素在$F$上代数，逐个添加便得到有限扩张$D/F$，且$z\in D$。因此$z$在$F$上代数，$LM/F$为代数扩张。
\end{enumerate}
''','(ii)通常在(i)的有限次数条件下使用；不要把乘积基误称为必然线性无关。','c7finite,c7tower,c7algtrans')
add(9,'代数扩张的自同态','固定一个元素的极小多项式，利用其根集合的有限性。',r'''
设$\sigma:K\to K$为$F$自同态。域同态保持单位元，核只能为零，故$\sigma$为单射。

任取$\alpha\in K$，令$f$为其在$F$上的极小多项式，$S=\{a\in K:f(a)=0\}$。$S$有限且含$\alpha$。因为$\sigma$固定$f$的系数，$\sigma(S)\subseteq S$。有限集合上的单射是满射，所以存在$\beta\in S$满足$\sigma(\beta)=\alpha$。每个$\alpha$均有原像，故$\sigma$满射，是$F$自同构。
''','整个扩张可以无限；所用有限集合是一个多项式的根集。','c7minimal')
add(10,'三个多项式的分裂域','先添加一个根，再利用剩余二次因子的判别式。',r'''
\begin{enumerate}[label=(\roman*)]
\item 取$r=\sqrt[4]2>0$。四个根为$r,-r,ir,-ir$，所以分裂域为$E=\Q(r,i)$：它包含全部根，而任一包含全部根的域均包含$r$和$ir/r=i$。$X^4-2$由素数2的艾森斯坦判别不可约，$[\Q(r):\Q]=4$。$\Q(r)\subset\R$，$i$不在其中，故$[E:\Q]=8$。
\item $X^3-2X-2$同样由素数2的艾森斯坦判别不可约。取一个实根$\alpha$，则
\[
f(X)=(X-\alpha)(X^2+\alpha X+\alpha^2-2),
\]
另外两个根为$(-\alpha\pm\sqrt{8-3\alpha^2})/2$。利用$\alpha^3=2\alpha+2$，逐次约去高次幂得
\[
(3\alpha^2-2)^2(8-3\alpha^2)=-76.
\]
所以$3\alpha^2-2\ne0$，且
\[
\Q(\alpha,\sqrt{8-3\alpha^2})=\Q(\alpha,\sqrt{-19}).
\]
前者正是由三个根生成的域。因$\Q(\alpha)$为实域，$\sqrt{-19}$不在其中，分裂域次数为$3\cdot2=6$。
\item $X^3-3X-1$若可约，必有有理根；可能的有理根$1,-1$均不是根，故不可约。取实根$\alpha$，剩余因子为$X^2+\alpha X+\alpha^2-3$。由$\alpha^3=3\alpha+1$得到
\[
(3\alpha^2-3)^2(12-3\alpha^2)=81.
\]
因此$3\alpha^2-3\ne0$，二次因子的判别式在$\Q(\alpha)$中有平方根$9/(3\alpha^2-3)$。全部根已在$\Q(\alpha)$内，分裂域就是$\Q(\alpha)$，次数为3。
\end{enumerate}
''','写出全部根，并同时证明所得域的最小性。','c7splitting,c7simpledeg,c4eisenstein')
add(11,'特征p中的重根二项式','用弗罗贝尼乌斯公式分解。',r'''
在特征$p$中反复使用$(a+b)^p=a^p+b^p$，得到
\[
X^{p^e}-1=(X-1)^{p^e}.
\]
唯一不同的根为$1\in F_p$，所以多项式已在$F_p$上分裂，分裂域就是$F_p$。
''','根的重数不增加生成分裂域所需的元素。','c7multiplicity,c7splitting')
add(12,'特征3中的六次多项式','先取三次幂，再添加不可约二次因子的根。',r'''
在$F_3[X]$中，
\[
X^6+2X^3+2=(X^2+2X+2)^3,\qquad
X^2+2X+2=(X+1)^2+1.
\]
$X^2+1$在$F_3$上没有根，因为平方只能为0或1。因此令
\[
E=F_3[i]=F_3[T]/(T^2+1),\qquad i^2=2,
\]
便得到一个9元域。原多项式的两个不同的根为$-1+i,-1-i$，各有重数3。它们生成$E$，故分裂域就是$E$。
''','先处理不可分重数，再处理不同的根。','c7simple,c7splitting,c7multiplicity')
add(13,'提高基域后的分裂域','分裂性与由根生成这两个条件均需核对。',r'''
设$f$的全部不同的根为$\alpha_1,\ldots,\alpha_s$。已知
\[
E=F(\alpha_1,\ldots,\alpha_s),\qquad F\subseteq K\subseteq E.
\]
$f$在$E$中仍分裂，且
\[
E=F(\alpha_1,\ldots,\alpha_s)\subseteq
K(\alpha_1,\ldots,\alpha_s)\subseteq E.
\]
所以$E=K(\alpha_1,\ldots,\alpha_s)$，符合$f$在$K$上的分裂域定义。
''','包含全部根的域不一定是分裂域，还必须由根生成。','c7splitting,c7generated')
add(14,'正规性不具有传递性','用两个二次正规扩张组成一个非正规扩张。',r'''
取$F=\Q$，$K=\Q(\sqrt2)$，$L=\Q(\sqrt[4]2)$。$K$是$X^2-2$在$F$上的分裂域；$L$是$X^2-\sqrt2$在$K$上的分裂域，故这两个扩张均正规。

但$X^4-2$在$\Q$上不可约，在$L$中有根$\sqrt[4]2$，却有根$i\sqrt[4]2$不在实域$L$中。因此$L/F$不正规。
''','代数性、可分性的传递性不能直接用于正规性。','c7normal,c4eisenstein')
add(15,'正规中间域的稳定性','自同构把元素送到其极小多项式的另一个根。',r'''
任取$\sigma\in\Aut_F(E)$和$\alpha\in K$。$\sigma(\alpha)$是$\alpha$在$F$上的极小多项式的根。由于$K/F$正规，该多项式的所有根均在$K$中，所以$\sigma(K)\subseteq K$。

对$\sigma^{-1}$重复论证得$\sigma^{-1}(K)\subseteq K$，施以$\sigma$即得$K\subseteq\sigma(K)$。因此$\sigma(K)=K$。
''','先得包含，再用逆自同构取得相反包含。','c7normal,c7minimal')
add(16,'稳定中间域的正规性','在有限正规扩张内，将共轭根之间的同构延拓为自同构。',r'''
必要性即\exref{7}{15}。证明充分性。设每个$\sigma\in\Aut_F(E)$均使$\sigma(K)=K$。

任取$\alpha\in K$，设$f$为其在$F$上的极小多项式。因$E/F$正规，$f$的全部根均在$E$内。对任一根$\beta$，有$F$同构
\[
F(\alpha)\longrightarrow F(\beta),\qquad\alpha\longmapsto\beta.
\]
$E$为某个$h\in F[X]$的分裂域，也为$h$在上述两个中间域上的分裂域。由分裂域同构延拓定理，上述同构延拓为$\sigma:E\to E$。于是$\beta=\sigma(\alpha)\in K$。

所以每个在$K$中有根的$F$上不可约多项式都在$K$中分裂，$K/F$正规。
''','延拓同构时需要使用$E/F$的正规性。','c7normal,c7splitiso,ex7:13,ex7:15')
add(17,'正规扩张的交与复合','交域逐根检验，复合域将每个元素放入一个有限分裂域。',r'''
两个域都在$F$上代数，故$K\cap L$及$KL$在$F$上代数（复合域使用\exref{7}{8}(iv)）。

若不可约多项式$f\in F[X]$在$K\cap L$中有根，则其所有根同时在$K$和$L$中，因而在$K\cap L$中。因此交域正规。

任取$\alpha\in KL$，选取有限多个$K\cup L$中的元素，使$\alpha$属于它们在$F$上生成的域。对这些元素取各自在$F$上的极小多项式。由$K/F,L/F$正规，来自$K$的元素的极小多项式的全部根均在$K$中，来自$L$的亦然。

将所选全部多项式的全部根加入$F$，所得$D$是它们乘积的分裂域，且$\alpha\in D\subseteq KL$。$D/F$有限正规，故$\alpha$在$F$上的极小多项式在$D$中分裂，也在$KL$中分裂。由此$KL/F$正规。
''','题目没有有限性条件，需先把所讨论的元素放入有限分裂域。','c7normal,c7splitting,ex7:8')
add(18,'正规扩张的基域扩大','先对有限分裂域作基域扩大，再取并。',r'''
任取$\alpha\in KL$，用有限多个$K$中元素及$L$中系数表示它。因$K/F$正规，所选$K$中元素在$F$上的极小多项式均在$K$中分裂。令$D\subseteq K$为这些多项式全部根在$F$上生成的域，则$D/F$为有限分裂域，且$\alpha\in LD$。

若这些多项式的乘积为$h\in F[X]$，$LD$恰为$h$在$L$上的分裂域，故$LD/L$有限正规。因此$\alpha$在$L$上的极小多项式在$LD\subseteq KL$中分裂。每个$\alpha$如此，且$KL/L$代数，所以$KL/L$正规。
''','分裂域作基域扩大后，仍由同一组根生成。','c7normal,c7splitting,ex7:8')

add(19,'正规扩张上的不可约因子','先用同构延拓证明自同构群传递地置换各因子，再比较根重数。',r'''
将$f$在$E[X]$中写成
\[
f=\prod_{j=1}^r f_j^{m_j},
\]
其中$f_j$两两不同且为首一不可约多项式。取$\Omega$为$f$与一个以$E$为分裂域的$F$上多项式之积的分裂域，故$\Omega/F$有限正规且包含$E$。

对任意$i,j$，取$f_i,f_j$的根$\alpha,\beta\in\Omega$。因$f$在$F$上不可约，$\alpha\mapsto\beta$给出$F(\alpha)\cong F(\beta)$，可延拓为$\Omega$的$F$自同构$\tau$。$E$由一个$F$上多项式的全部根生成，所以$\tau(E)=E$。令$\sigma=\tau|_E$。$f_i^\sigma$为$\beta$在$E$上的首一极小多项式，故
\[
f_i^\sigma=f_j.
\]
这里$g^\sigma$指对$g$的每个系数施以$\sigma$。因此$G=\Aut_F(E)$在这些因子上传递地作用。
\begin{enumerate}[label=(\roman*)]
\item 系数自同构保持次数，且由$f^\sigma=f$及唯一因子分解保持因子的指数，所以所有$\deg f_j$相等，所有$m_j$也相等，记为$m$。

特征0时，不可约多项式均无重根，所以$m=1$。特征$p$时，原笔记的不可分多项式分解给出$f$的每个根有相同重数$p^a$；每个$f_j$的根有重数$p^{b_j}$。自同构保持形式导数及迭代提取$p$次幂的次数，故所有$b_j$相等，记作$b$。比较同一根在$f$中的重数，得
\[
m p^b=p^a,\qquad m=p^{a-b}.
\]
令$e=a-b\ge0$，即得$f=(f_1\cdots f_r)^{p^e}$。特征0时该式中的指数约定为1。
\item $H$是$f_1$的稳定子群：恒等映射固定$f_1$，复合与逆也固定$f_1$。并且
\[
f_1^\sigma=f_1^\tau
\quad\Longleftrightarrow\quad \tau^{-1}\sigma\in H
\quad\Longleftrightarrow\quad \sigma H=\tau H.
\]
这里自同构按函数复合相乘。因此不同左陪集对应不同的因子；传递性又说明全部因子都能取得。于是$r'=r$，代入(i)的分解即得
\[
f(X)=\left[\prod_{i=1}^{r'}f_1^{\sigma_i}(X)\right]^{p^e}.
\]
\end{enumerate}
''','传递性要在共同分裂域中证明；共同指数还要比较不可分重数。','c7splitiso,c7rootiso,c7inseparable,c7normal')
add(20,'有限正规扩张中的可分与纯不可分部分','沿用共轭根与同构延拓的方法，不预先使用伽罗瓦对应。',r'''
先说明所用术语。在特征$p>0$时，代数元$a$纯不可分是指$a^{p^s}\in F$对某个$s\ge0$成立；等价地，它的极小多项式只有一个不同的根。后一等价由极小多项式写成$\psi(X^{p^s})$、$\psi$不可约可分得到。特征0时，纯不可分元只有$F$中元素。

本题还反复使用以下事实：有限正规扩张中的同一$F$上不可约多项式的任意两个根，可以由$E$的某个$F$自同构互相送到。证明是先作两个根生成的单扩张之间的同构，再按\exref{7}{16}的方式延拓。
\begin{enumerate}[label=(\roman*)]
\item 所有$\sigma\in G$都固定$0,1$，且对共同不动的$a,b$，也固定$a-b,ab$和$b^{-1}$（$b\ne0$）。所以共同不动点集$L$为包含$F$的子域。

若$a\in L$，其极小多项式的每个根都在$E$内，并为某个$\sigma(a)$，故只能为$a$。所以$a$纯不可分。反之，纯不可分元只有一个共轭根，必为所有$\sigma$固定。因此$L$恰由$E$中在$F$上纯不可分的元素组成。
\item $K$为$E$中在$F$上可分的元素组成的子域；其为域的理由见原笔记可分扩张的塔式定理及其证明。若不可约$f\in F[X]$在$K$中有根，则它可分，且由$E/F$正规，其全部根在$E$中。这些根仍在$F$上可分，因而均在$K$中。故$K/F$正规。
\item 同时可分与纯不可分的元素的极小多项式只有一个单根，故次数为1，所以$L\cap K=F$。

特征0时$K=E,L=F$，结论成立。设特征为$p$，任取$a\in E$，其极小多项式为$f(X)=\psi(X^{p^s})$，$\psi$可分，故$a^{p^s}\in K$。将$f$的全部不同的根记为$a_1,\ldots,a_d$，其中包含$a$，并令
\[
q(X)=\prod_{j=1}^d(X-a_j).
\]
$G$置换这些根，所以固定$q$的每个系数，即$q\in L[X]$。在$LK[X]$中，$a$的极小多项式同时整除$q(X)$与$X^{p^s}-a^{p^s}$。前者无重根，后者只有一个不同的根，故其公因式次数至多为1。于是$a\in LK$。这证明$E\subseteq LK$；反向包含由$L,K\subseteq E$得到，故$E=LK$。
\item 由(ii)或\exref{7}{15}，每个$\sigma\in G$保持$K$，限制映射
\[
\rho:G\longrightarrow G',\qquad\sigma\longmapsto\sigma|_K
\]
是群同态。若$\rho(\sigma)=1$，$\sigma$既固定$K$，又按$L$的定义固定$L$，故固定$LK=E$，所以$\rho$单射。

给定$\tau\in G'$，因$E$为某个$F$上多项式在$K$上的分裂域，且$\tau$固定该多项式的系数，分裂域同构延拓定理把$\tau$延拓为$E$的$F$自同构。故$\rho$满射，$G\cong G'$。
\end{enumerate}
''','不动域在这里未必等于$F$；不可分部分必须保留。','c7inseparable,c7septower,c7splitiso,ex7:16')

def operation_table(labels,operation):
    rows=[r'\begin{center}\scriptsize\setlength{\tabcolsep}{3pt}',r'\begin{tabular}{c|'+'c'*len(labels)+'}',
          '$'+operation[0]+'$ & '+' & '.join('$'+v+'$' for v in labels)+r'\\\hline']
    for i,a in enumerate(labels):rows.append('$'+a+'$ & '+' & '.join('$'+labels[operation[1](i,j)]+'$' for j in range(len(labels)))+r'\\')
    return '\n'.join(rows+[r'\end{tabular}\end{center}'])
labels9=['0','1','2','u','u+1','u+2','2u','2u+1','2u+2']
def mul9(i,j):
    a,b=i%3,i//3;c,d=j%3,j//3
    return (a*c+2*b*d)%3+3*((a*d+b*c)%3)
table9a=operation_table(labels9,('+',lambda i,j:(i%3+j%3)%3+3*((i//3+j//3)%3)))
table9m=operation_table(labels9,(r'\cdot',mul9))
powers=[1,2,4,3,6,7,5];codes=[0]+powers
labels8=['0','1','v','v^2','v^3','v^4','v^5','v^6']
table8a=operation_table(labels8,('+',lambda i,j:codes.index(codes[i]^codes[j])))
table8m=operation_table(labels8,(r'\cdot',lambda i,j:0 if i*j==0 else 1+(i+j-2)%7))
add(21,'九元域与八元域的完整运算表','以不可约多项式的商域构造有限域，并用余式运算列出两张表。',r'''
\begin{enumerate}[label=(\roman*)]
\item 在$F_3$中平方只有0和1，故$X^2+1$无根而不可约。取
\[
F_9=F_3[X]/(X^2+1),\qquad u=\overline X,\qquad u^2=2.
\]
每个元素唯一写成$a+bu$，$a,b\in F_3$，故共有9个元素。商环为域，运算为
\begin{align*}
(a+bu)+(c+du)&=(a+c)+(b+d)u,\\
(a+bu)(c+du)&=(ac+2bd)+(ad+bc)u,
\end{align*}
系数均模3计算。完整加法表和乘法表如下。
'''+table9a+table9m+r'''
\item $X^3+X+1$在$F_2$中取0、1的值均为1，所以没有一次因子；三次多项式可约必有一次因子，故它不可约。取
\[
F_8=F_2[X]/(X^3+X+1),\qquad v=\overline X,\qquad v^3=v+1.
\]
余式$ a+bv+cv^2$给出8个元素。由关系$v^3=v+1$逐次相乘，得
\[
v^3=v+1,\quad v^4=v^2+v,\quad
v^5=v^2+v+1,\quad v^6=v^2+1,\quad v^7=1.
\]
因此非零元素恰为$1,v,\ldots,v^6$。加法按上述多项式表达式的系数模2相加；非零元素乘法将指数模7相加。两张完整运算表为
'''+table8a+table8m+r'''
\end{enumerate}
''','表中每个符号均已对应一个唯一的低次余式。','c7simple,c7finitefield')
add(22,'有限域上的不可约多项式计数','用弗罗贝尼乌斯轨道判定根的次数，再对因子乘积及次数作默比乌斯反演。',r'''
取$f$的一个根$\alpha$。因$f$不可约，将它除以首项系数即得$\alpha$的首一极小多项式，故$[F_p(\alpha):F_p]=n$。取一组基，每个坐标有$p$种取法，因而该域有$p^n$个元素。由有限域的性质，$\alpha^{p^n}=\alpha$。

记$\sigma(a)=a^p$，取使$\sigma^d(\alpha)=\alpha$的最小正整数$d$。若$\sigma^m(\alpha)=\alpha$，写$m=qd+r$，$0\le r<d$，则
\[
\alpha=\sigma^{qd+r}(\alpha)=\sigma^r(\alpha).
\]
由$d$的最小性知$r=0$。反之，若$d\mid m$，反复应用$\sigma^d(\alpha)=\alpha$即得$\sigma^m(\alpha)=\alpha$。特别地，$d\mid n$。

由于$\sigma$把$\alpha,\alpha^p,\ldots,\alpha^{p^{d-1}}$依次送到下一项，最后一项又送回$\alpha$，对
\[
g(X)=\prod_{j=0}^{d-1}(X-\alpha^{p^j})
\]
的系数施以$\sigma$只会改变因子的排列。因此每个系数$c$均满足$c^p=c$。多项式$X^p-X$的次数为$p$，而$F_p$的$p$个元素都是它的根，故$c\in F_p$。于是$g\in F_p[X]$。因$g(\alpha)=0$，极小多项式整除$g$，故$n\le d$。再由$d\mid n$得$d=n$。
\begin{enumerate}[label=(\roman*)]
\item $f\mid X^{p^m}-X$等价于$\alpha^{p^m}=\alpha$，也就是上述轨道的周期$n$整除$m$。
\item $X^{p^n}-X$的根集为$p^n$元域，且导数为$-1$，所有根均为单根。若$n\mid m$，迭代弗罗贝尼乌斯映射可知每个根也满足$X^{p^m}-X$，故整除成立。

反之，取$p^n$元域乘法群的生成元$\gamma$，它生成整个域，故在$F_p$上的次数为$n$。若整除成立，则$\gamma^{p^m}=\gamma$，由(i)得$n\mid m$。
\item 由(i)，$X^{p^n}-X$的首一不可约因子恰为次数$d\mid n$的全部首一不可约多项式。又其导数为$-1$，每个因子只出现一次，故
\[
X^{p^n}-X=\prod_{d\mid n}P_d(X).
\]
\item 依照\proofref{c7cyclotomic}{原笔记“分圆域”节中默比乌斯函数的定义及其后引理的证明}，令$\mu(1)=1$。若$a$含某个素数的平方因子，则令$\mu(a)=0$。若$a$为$k$个不同素数的乘积，则令$\mu(a)=(-1)^k$。

当$a=1$时，约数和中只有$\mu(1)$一项。当$a>1$时，设$a$的不同素因子为$q_1,\ldots,q_r$。在$a$的约数中，凡含有平方因子的项对和式都没有贡献。其余约数恰由这$r$个素数各取一次或不取而得到，什么都不取时所得约数为$1$。每多取一个素数，函数值便变一次号。因而展开下面的乘积时，每个子集恰给出相应约数的一项，故
\begin{align*}
\sum_{k\mid a}\mu(k)
&=\prod_{i=1}^r(1+\mu(q_i))\\
&=(1-1)^r=0.
\end{align*}
连同$a=1$的情形，得
\[
\sum_{k\mid a}\mu(k)=\begin{cases}1,&a=1,\\0,&a>1.\end{cases}
\]

依照\proofref{c7cyclotomic}{原笔记中分圆多项式乘积公式的证明}，把负指数看作取倒数，先在$F_p(X)$中考察
\[
H(X)=\prod_{d\mid n}(X^{p^d}-X)^{\mu(n/d)}.
\]
固定一个首一不可约多项式$g$，记$\deg g=e$。由(i)，当且仅当$e\mid d$时，$g$整除$X^{p^d}-X$。又因该多项式的导数为$-1$，此时$g$只出现一次。若$e\nmid n$，任何$d\mid n$都不可能是$e$的倍数，故$g$在分子、分母中都不出现。

设$e\mid n$。对每个满足$e\mid d\mid n$的$d$，当$\mu(n/d)$为$1$时，分子中出现一次$g$，为$-1$时，分母中出现一次$g$，为$0$时两者都不出现。故分子中$g$的重数减去分母中$g$的重数为
\[
\sum_{e\mid d\mid n}\mu(n/d).
\]
令$k=n/d$。由$n=dk$得$n/e=(d/e)k$，所以$k\mid n/e$。反过来，任取$k\mid n/e$，写$n/e=kj$，则$d=n/k=ej$满足$e\mid d\mid n$。这两个取法互逆，因而
\[
\sum_{e\mid d\mid n}\mu(n/d)
=\sum_{k\mid n/e}\mu(k)
=\begin{cases}0,&e<n,\\1,&e=n.\end{cases}
\]
因此约去公因子后，次数小于$n$的因子全部消去，次数为$n$的首一不可约多项式各留下一个。由于分子、分母都是首一多项式，约分后常数因子为$1$。按$P_n$的定义便得
\[
P_n(X)=\prod_{d\mid n}(X^{p^d}-X)^{\mu(n/d)}.
\]

\item 每个不可约多项式除以它的首项系数，就得到与它相伴的首一多项式。两个首一多项式若相伴，比较首项系数知二者相等。故$P_e$恰有$N_e$个次数为$e$的因子，从而$\deg P_e=eN_e$。

对每个$d\mid n$，将(iii)中的$n$换成$d$并比较两边次数，得
\[
p^d=\sum_{e\mid d}eN_e.
\]
把每个等式乘以$\mu(n/d)$，再对$d\mid n$求和。由于和式有限，可先固定$e$。此时$eN_e$恰在$e\mid d\mid n$的各项中出现，故
\begin{align*}
\sum_{d\mid n}\mu(n/d)p^d
&=\sum_{d\mid n}\sum_{e\mid d}\mu(n/d)eN_e\\
&=\sum_{e\mid n}eN_e\sum_{e\mid d\mid n}\mu(n/d)\\
&=\sum_{e\mid n}eN_e\sum_{k\mid n/e}\mu(k).
\end{align*}
由(iv)，当$e<n$时内和为$0$，当$e=n$时内和为$1$，所以右边只剩$nN_n$。这里比较的是多项式的次数，所得等式在整数中成立。两边除以$n$，得
\[
N_n=\frac1n\sum_{d\mid n}\mu(n/d)p^d.
\]
\end{enumerate}
''','乘积反演在有理函数域中进行；计数反演在整数中进行。','c7finitefield,c7frobenius,c7cyclotomic')
add(23,'一族特征2多项式的可约性','低次逐项排除因子，高次利用根所在有限域的次数上界。',r'''
题中$n$取正整数；若允许$n=0$，多项式为1，不属于不可约多项式。

对任意正整数$n$，把$0,1$代入$X^{2^n}+X+1$，所得的值均为$1$，故它没有一次因子。$n=1$时它为二次式，因而不可约。

当$n=2$时，若四次式可约，由于没有一次因子，只能分成两个不可约二次式。设$X^2+bX+c$不可约。代入$0$得$c\ne0$，故$c=1$。再代入$1$得$1+b+1=b\ne0$，故$b=1$。于是只需考察$X^2+X+1$。取其根$\alpha$，由
\[
\alpha^3-1=(\alpha-1)(\alpha^2+\alpha+1)=0
\]
得$\alpha^3=1$，因而
\[
\alpha^4+\alpha+1=\alpha+\alpha+1=1\ne0.
\]
所以二次式也不整除，四次式不可约。

当$n>2$时，取$f_n=X^{2^n}+X+1$的任一根$\alpha$。在特征2中，
\begin{align*}
\alpha^{2^n}&=\alpha+1,\\
\alpha^{2^{2n}}&=(\alpha+1)^{2^n}=\alpha^{2^n}+1=\alpha.
\end{align*}
故$\alpha$属于$2^{2n}$元域，其在$F_2$上的次数至多为$2n$。当$n=3$时，$2n=6<8=2^n$。若$n\ge3$且$2n<2^n$，则$2(n+1)\le4n<2^{n+1}$。由归纳法，对每个$n>2$都有$2n<2^n$。因而$\alpha$的极小多项式是$f_n$的真因子，$f_n$可约。
''','这里根所在域的元素个数为$2^{2n}$，扩张次数才是$2n$。','c7finitefield,ex7:22')
add(24,'有限域中的两平方和','特征2时用平方映射；奇特征时比较两个集合的大小。',r'''
设域有$q$个元素。若特征为2，若$x^2=y^2$，则$(x-y)^2=x^2-y^2=0$。域中没有非零零因子，故$x=y$。平方映射是有限集合到自身的单射，因而也是满射。任一$a$可写为$b^2=b^2+0^2$。

若特征不为2，由$x^2-y^2=(x-y)(x+y)$，知$x^2=y^2$当且仅当$y=x$或$y=-x$。对$x\ne0$，因$2x\ne0$，$x$与$-x$不同。故$q-1$个非零元素恰好两两配成一对，每对给出一个不同的平方。把$0$也计入，平方元集合$S$的元素个数为
\[
|S|=1+\frac{q-1}{2}=\frac{q+1}{2}.
\]
任取$a$，令$a-S=\{a-s:s\in S\}$。由于$a-(a-s)=s$，映射$s\mapsto a-s$给出$S$到$a-S$的双射，故$|a-S|=|S|$。因此$|S|+|a-S|=q+1>q$，两个集合必相交。取$s=a-t$，其中$s,t\in S$，写$s=b^2,t=c^2$，即得$a=b^2+c^2$。
''','计数时必须将0也包括在平方集合中。','c7finitefield')
add(25,'纯不可分性的传递性','对每个元素依次取$p$的幂。',r'''
特征0时两个纯不可分扩张都平凡，结论成立。设特征为$p>0$。任取$a\in L$，由$L/K$纯不可分，存在$r\ge0$使$a^{p^r}\in K$；再由$K/F$纯不可分，存在$s\ge0$使
\[
(a^{p^r})^{p^s}=a^{p^{r+s}}\in F.
\]
所以每个$a$在$F$上纯不可分，$L/F$纯不可分。
''','幂指数可以依赖所取元素，不要求统一。','c7pure')
add(26,'可分元与纯不可分元的合成','先证明可分元可由任意$p$次幂恢复，再消去纯不可分元。',r'''
先证所需结论：若$a$在特征$p$的$F$上可分，则对任意$q=p^r$，
\[
F(a)=F(a^q).
\]
事实上，$a$在$F(a^q)$上的极小多项式既整除其在$F$上的可分极小多项式，又整除只有一个不同根的$X^q-a^q$，故次数为1。

特征0时$\beta\in F$，两问直接由加减$\beta$或除以非零$\beta$成立。以下设特征为$p$，取$q=p^r$使$\beta^q\in F$。
\begin{enumerate}[label=(\roman*)]
\item 置$c=\alpha+\beta$，则$\alpha^q=c^q-\beta^q\in F(c)$。由上述结论，$\alpha\in F(\alpha^q)\subseteq F(c)$，继而$\beta=c-\alpha\in F(c)$。故$F(\alpha,\beta)\subseteq F(c)$；反向包含由$c\in F(\alpha,\beta)$得出。
\item 置$c=\alpha\beta$。因$\beta\ne0$，有$\alpha^q=c^q/\beta^q\in F(c)$。仍得$\alpha\in F(c)$，再由$\alpha\ne0$得$\beta=c/\alpha\in F(c)$。两个包含给出$F(\alpha,\beta)=F(c)$。
\end{enumerate}
''','两个非零条件用于除法；恢复可分元的理由不可省略。','c7inseparable,c7pure,c7derivative')
add(27,'纯不可分二项式的不可约性','由唯一根判定极小多项式，再利用$a$不是$p$次幂。',r'''
这里$F^p=\{b^p:b\in F\}$。在代数闭域中取$\alpha^{p^e}=a$。$X^{p^e}-a=(X-\alpha)^{p^e}$只有一个不同的根，所以$\alpha$的首一极小多项式必为
\[
X^{p^r}-b,\qquad b\in F,\quad 0\le r\le e.
\]
这是不可分多项式形式$\psi(X^{p^r})$在只有一个不同根时的情形：可分的$\psi$必须为一次式。

若$r<e$，则$a=(\alpha^{p^r})^{p^{e-r}}=b^{p^{e-r}}\in F^p$，与条件矛盾。故$r=e$，极小多项式就是$X^{p^e}-a$，它不可约。
''','不能仅从多项式只有一个不同根就断言它不可约。','c7inseparable,c7pth')
add(28,'次数与特征互素时的可分性','先用导数判定不可约多项式，再对每个元素使用塔式。',r'''
\begin{enumerate}[label=(\roman*)]
\item 记$\deg f=d$，首项系数为$a\ne0$。因$p\nmid d$，$f'$的首项系数$da\ne0$，所以$f'\ne0$。不可约的$f$与较低次的$f'$互素，故$f$无重根，即可分。
\item 任取$\alpha\in K$。由次数乘法公式，$[F(\alpha):F]\mid[K:F]$，因此其极小多项式的次数与$p$互素。由(i)，$\alpha$可分。每个元素均可分，故$K/F$可分。
\end{enumerate}
''','有限扩张的可分性要对每一个元素验证。','c7derivative,c7tower')
add(29,'由p次幂恢复可分代数元','必要性沿用第26题；充分性先排除超越元，再排除不可分元。',r'''
若$\alpha$在$F$上代数可分，\exref{7}{26}证明开头已给出$F(\alpha)=F(\alpha^{p^n})$对所有$n\ge1$成立。

反之，设这些等式全部成立。若$\alpha$超越，则
\[
1,\alpha,\ldots,\alpha^{p-1}
\]
在$F(\alpha^p)$上线性无关：将一个线性关系的系数通分，会得到$\sum_{j=0}^{p-1}P_j(\alpha^p)\alpha^j=0$，$P_j\in F[X]$；其中不同$j$的单项式次数模$p$不同，故不能互相抵消。超越性迫使所有$P_j$均为零。这与$F(\alpha)=F(\alpha^p)$矛盾，故$\alpha$代数。

将其极小多项式写成$f(X)=\psi(X^{p^e})$，$\psi$不可约可分。若$e>0$，则$\alpha^{p^e}$的极小多项式为$\psi$，所以
\[
[F(\alpha^{p^e}):F]=\deg\psi
<p^e\deg\psi=[F(\alpha):F],
\]
违反假设的域相等。于是$e=0$，$f$可分。
''',r'题目没有预设$\alpha$代数，充分性必须补上这一部分。','c7inseparable,ex7:26')
add(30,'唯一嵌入与纯不可分性','利用共轭根及有限代数扩张的逐元嵌入延拓。',r'''
若$K/F$纯不可分，任取$F$嵌入$\sigma:K\to E$。特征$p$时，对每个$a\in K$选$q=p^r$使$a^q\in F$，则$\sigma(a)^q=a^q$。域中$X^q-a^q$只有一个不同的根，故$\sigma(a)=a$。特征0时$K=F$，结论也成立。

反之，若$K/F$不纯不可分，有$a\in K$的极小多项式$f\in F[X]$具有至少两个不同的根。$E/F$正规，故可取另一个根$b\in E$，得到嵌入$F(a)\to E$，$a\mapsto b$。

说明它能延拓到$K$。因$K/F$有限，可写$K=F(a,a_2,\ldots,a_s)$。假设嵌入已定义在$D=F(a,a_2,\ldots,a_j)$上，将$a_{j+1}$在$D$上的极小多项式的系数按该嵌入变换。所得不可约多项式整除$a_{j+1}$在$F$上的极小多项式，因为原来的整除式经系数变换仍成立。后者在$E$中完全分裂，所以变换后的多项式在$E$内有根；选择一个根，按单根扩张的同构定理延拓嵌入。有限次后得到$K\to E$的$F$嵌入，并仍把$a$送到$b\ne a$，与唯一性矛盾。
''','唯一的是到正规闭包中的嵌入，不仅是$K$自身的自同构。','c7normal,c7rootiso,c7pure')

add(31,'非单的有限纯不可分扩张','按$x,y$的指数模$p$分组，构造一组$p^2$元基。',r'''
\begin{enumerate}[label=(\roman*)]
\item 任意有理函数的$p$次幂满足
\[
\left(\frac{A(x,y)}{B(x,y)}\right)^p
=\frac{A(x^p,y^p)}{B(x^p,y^p)}\in F_p(x^p,y^p),
\]
因为系数属于$F_p$。反之，右边任意有理函数都可按此公式取$p$次根，故$K^p=F_p(x^p,y^p)=F$。
\item 证明$\{x^iy^j:0\le i,j<p\}$为$K/F$的一组基。每个多项式按两指数模$p$分组，属于这些单项式的$F$线性张成。对非零多项式$B$，$1/B=B^{p-1}/B^p$，且$B^p\in F$，故每个有理函数也在该张成中。

若存在$F$线性关系，将系数在$F_p[x^p,y^p]$中通分，得到
\[
\sum_{0\le i,j<p} A_{ij}(x^p,y^p)x^iy^j=0.
\]
不同$(i,j)$所含单项式的两指数模$p$不同，不能抵消，故所有$A_{ij}=0$。这证明线性无关，从而$[K:F]=p^2$。

然而每个$a\in K$均满足$a^p\in F$，所以$[F(a):F]\le p$，不可能有$F(a)=K$。因此不是单扩张。
\item $F$为无限域，因为$x^p$在$F_p$上超越。对$c\in F$令$L_c=F(x+cy)$。由(ii)的基，$x+cy\notin F$，故$[L_c:F]=p$。

若$c\ne d$而$L_c=L_d$，则该域含有
\[
y=\frac{(x+cy)-(x+dy)}{c-d},\qquad x=(x+cy)-cy,
\]
从而等于$K$，与其次数为$p<p^2$矛盾。因此$L_c$两两不同，给出无穷多个真中间域。
\end{enumerate}
''','纯不可分并不保证单扩张；本例每个元素的次数都不超过$p$。','c7simpledeg,c7pure')
add(32,'分圆多项式的三个恒等式','使用原笔记的默比乌斯乘积公式；第二问单独保留并说明$n=1$的例外。',r'''
由\proofref{c7cyclotomic}{原笔记“分圆域”节的乘积公式}，在$\Q(X)$中有
\[
\Phi_n(X)=\prod_{d\mid n}(X^d-1)^{\mu(n/d)}.
\]
其中指数为$-1$的因子写在分母中。以下还要用到\exref{7}{22}(iv)所证的约数和公式。

设$q$为素数且$q\nmid a$。若$a$含有平方因子，则$qa$也含有同一个平方因子，因而$\mu(qa)=\mu(a)=0$。若$a$为$k$个不同素数的乘积，则$qa$恰有$k+1$个不同的素因子，且各只出现一次。由定义得$\mu(qa)=(-1)^{k+1}=-\mu(a)$。这里$a=1$时取$k=0$。所以只要$q\nmid a$，总有
\[
\mu(qa)=-\mu(a).
\]

\begin{enumerate}[label=(\roman*)]
\item 令$r=p_1\cdots p_s$，$k=n/r$。任取$d\mid n$，写成
\[
d=\prod_{i=1}^s p_i^{a_i},\qquad
\frac nd=\prod_{i=1}^s p_i^{r_i-a_i},\qquad 0\le a_i\le r_i.
\]
若某个$r_i-a_i\ge2$，则$p_i^2\mid n/d$，故$\mu(n/d)=0$，对应因子等于$1$。其余各项中，每个$a_i$只能取$r_i-1$或$r_i$。从$d$中提出$k=\prod_i p_i^{r_i-1}$后，每个素数$p_i$的指数只能为$0$或$1$，故$d=ke$，其中$e\mid r$。

反之，每个$e\mid r$都给出$d=ke\mid n$，且$n/d=r/e$不含平方因子。因而恰可用$e\mid r$遍历所有指数非零的项。代入原式，得
\begin{align*}
\Phi_n(X)
&=\prod_{e\mid r}(X^{ke}-1)^{\mu(r/e)}\\
&=\prod_{e\mid r}\bigl((X^k)^e-1\bigr)^{\mu(r/e)}\\
&=\Phi_r(X^k).
\end{align*}

\item 因$n$为奇数，$2n$的每个奇约数都是$n$的约数，每个偶约数除以$2$后也都是$n$的约数。反过来，对每个$d\mid n$，$d$和$2d$分别是$2n$的奇约数和偶约数。把这两类因子分开，又因$2\nmid n/d$，由前面的计算得
\begin{align*}
\Phi_{2n}(X)
&=\prod_{d\mid n}(X^d-1)^{\mu(2n/d)}
  \prod_{d\mid n}(X^{2d}-1)^{\mu(n/d)}\\
&=\prod_{d\mid n}\left(\frac{X^{2d}-1}{X^d-1}\right)^{\mu(n/d)}\\
&=\prod_{d\mid n}(X^d+1)^{\mu(n/d)}.
\end{align*}
另一方面，因每个$d\mid n$均为奇数，$(-X)^d-1=-(X^d+1)$，故
\begin{align*}
\Phi_n(-X)
&=\prod_{d\mid n}\bigl[-(X^d+1)\bigr]^{\mu(n/d)}\\
&=(-1)^{\sum_{d\mid n}\mu(n/d)}
  \prod_{d\mid n}(X^d+1)^{\mu(n/d)}.
\end{align*}
当指数为$-1$时，因$(-1)^{-1}=-1$，仍可这样提出负号。随$d$遍历$n$的正约数，$n/d$也恰好遍历这些约数一次。若$n>1$，则
\[
\sum_{d\mid n}\mu(n/d)=\sum_{e\mid n}\mu(e)=0.
\]
因而上式中的符号为$1$，比较两式即得$\Phi_{2n}(X)=\Phi_n(-X)$。

若$n=1$，上述和为$\mu(1)=1$，负号没有消去。此时$\Phi_1(-X)=-X-1$，而$\Phi_2(X)=X+1$，故原题第二问须补上$n>1$这一条件。

\item 因$p\nmid n$，$pn$中素因子$p$的指数恰为$1$。对任意$D\mid pn$，若$p\nmid D$，则$D\mid n$。若$p\mid D$，则$D=pd$，其中$d\mid n$。反过来，每个$d\mid n$都给出这两类约数$d,pd$，且两类互不相交。

第一类约数对应的指数为$\mu(pn/d)=-\mu(n/d)$，第二类对应的指数为$\mu(pn/(pd))=\mu(n/d)$。因此
\begin{align*}
\Phi_{pn}(X)
&=\prod_{d\mid n}(X^d-1)^{-\mu(n/d)}
  \prod_{d\mid n}(X^{pd}-1)^{\mu(n/d)}\\
&=\frac{\prod_{d\mid n}\bigl((X^p)^d-1\bigr)^{\mu(n/d)}}
        {\prod_{d\mid n}(X^d-1)^{\mu(n/d)}}\\
&=\frac{\Phi_n(X^p)}{\Phi_n(X)}.
\end{align*}
最后一步分别将乘积公式用于$X^p$和$X$。两边乘以$\Phi_n(X)$，便得到多项式恒等式$\Phi_n(X^p)=\Phi_n(X)\Phi_{pn}(X)$。
\end{enumerate}
''','拆分约数时，先检查新添的素数是否整除原数。代入负数时，还须计算所有指数之和。','c7cyclotomic,ex7:22')
add(33,'分圆域的最大实子域','将单位根视为其与逆元之和上的二次元。',r'''
由$\zeta^n=1$得$|\zeta|^n=1$，所以$|\zeta|=1$，进而$\bar\zeta=\zeta^{-1}$。令$t=\zeta+\zeta^{-1}=2\operatorname{Re}\zeta\in\R$。将等式$t=\zeta+\zeta^{-1}$两边乘以$\zeta$，得$\zeta^2-t\zeta+1=0$，故$\zeta$满足
\[
X^2-tX+1=0,
\]
所以$[\Q(\zeta):\Q(t)]\le2$。若$\zeta$为实数，则由$|\zeta|=1$得$\zeta=\pm1$，其阶至多为$2$，与$\ord(\zeta)=n>2$矛盾。故$\zeta$不是实数，而$\Q(t)\subseteq\R$，故该次数恰为2。由分圆域次数公式与塔式，
\[
[\Q(t):\Q]=\frac{[\Q(\zeta):\Q]}2=\frac{\varphi(n)}2.
\]
进一步，每个$z\in\Q(\zeta)$唯一写成$a+b\zeta$，$a,b\in\Q(t)\subseteq\R$。若$z$为实数，取共轭并相减得$b(\zeta-\zeta^{-1})=0$。因$\zeta\ne\zeta^{-1}$，有$b=0$，故$z\in\Q(t)$。于是
\[
\Q(\zeta)\cap\R=\Q(\zeta+\zeta^{-1}),
\]
这正是其最大实子域。
''','次数相等之外，还应明确证明所有实元素都属于该子域。','c7cyclotomic,c7tower')
add(34,'代数元的可分p次幂','直接应用不可约多项式的不可分指数分解。',r'''
将$\alpha$在$F$上的极小多项式写成
\[
f(X)=\psi(X^{p^r}),
\]
其中$\psi\in F[X]$不可约可分、$r\ge0$。于是$\psi(\alpha^{p^r})=0$，且$\psi$正是$\alpha^{p^r}$的极小多项式，故$\alpha^{p^r}$可分。

若$[K:F]=n$，则由$F(\alpha)\subseteq K$，
\[
p^r\le p^r\deg\psi=\deg f=[F(\alpha):F]\le n.
\]
取对数得$r\le\log n/\log p$。
''','应取去除全部不可分重数后的指数，而非任意大的指数来验证上界。','c7inseparable,c7tower')
add(35,'有限扩张的可分闭包','对有限生成元统一取$p$次幂，使剩余扩张纯不可分。',r'''
写$K=F(\alpha_1,\ldots,\alpha_s)$。由\exref{7}{34}，选取正整数$r$，使每个$\alpha_i^{p^r}$都在$F$上可分；若原来所需指数为0，可增大为1。增大指数仍可分，因为可分扩张的子域仍可分。

令$q=p^r$，$L=F(K^q)$。弗罗贝尼乌斯公式对有理式同样成立，因而
\[
L=F(\alpha_1^q,\ldots,\alpha_s^q).
\]
这里包含“$\supseteq$”直接成立；反向包含由$\beta\in K$的任意有理式取$q$次幂后，系数仍在$F$中得到。故$L/F$有限可分。

对每个$\beta\in K$有$\beta^q\in L$，所以$K/L$纯不可分。若$\beta$在$F$上可分，则它在$L$上的极小多项式整除一个$F$上的可分多项式，所以也可分；同时它在$L$上纯不可分。因此其极小多项式次数为1，$\beta\in L$。反之$L$的每个元素均在$F$上可分，故$L$正是$F$在$K$中的可分闭包。
''','统一指数依赖有限生成性；确定闭包还要证明包含所有可分元。','c7septower,c7pure,ex7:34')
add(36,'有限单扩张的必要条件','在$F(K^p)$上，生成元满足一个$p$次方程。',r'''
特征0时已满足题目的第一种情形。设特征为$p>0$，且$K=F(\alpha)$。有
\[
F(K^p)=F(\alpha^p),
\]
因为$K$中每个有理式的$p$次幂均为$\alpha^p$与$F$中系数的有理式，而$\alpha^p\in K^p$。$\alpha$在此域上满足$X^p-\alpha^p=0$，故
\[
[K:F(K^p)]=[F(\alpha):F(\alpha^p)]\le p.
\]
''','$K^p$不一定包含$F$，故需要写$F(K^p)$。','c7simpledeg,c7pure')
add(37,'有限单扩张的充分条件','反复取$p$次幂，直到到达可分闭包，再用本原元素定理。',r'''
特征0时有限扩张可分，由原笔记本原元素定理即为单扩张。以下设特征为$p>0$。令
\[
F_i=F(K^{p^i}),\qquad i\ge0,
\]
故$F_0=K$，$F_{i+1}\subseteq F_i$。$K/F_1$纯不可分，且每个元素的$p$次幂在$F_1$中。逐次添加有限多个生成元，每一步次数为1或$p$，故$[K:F_1]$为$p$的幂。由假设，它只能为1或$p$。

若$K=F_1=F(K^p)$，对此等式取$p^i$次幂并与$F$合成，可得$F_i=F_{i+1}$，所以全部$F_i=K$。由\exref{7}{35}，充分大的$i$使$F_i$为可分闭包，故$K/F$本身可分，由本原元素定理为单扩张。

若$[K:F_1]=p$，取$\alpha\in K\setminus F_1$，则由\exref{7}{1}，$K=F_1(\alpha)$。对该等式取$p^i$次幂再与$F$合成，得到
\[
F_i=F_{i+1}(\alpha^{p^i})\qquad(i\ge0).
\]
由此归纳得$K=F_i(\alpha)$对每个$i$成立：已知$K=F_i(\alpha)$时，代入上式，并利用$\alpha^{p^i}\in F(\alpha)$即可。

选$r$使$F_r=L$为$F$在$K$中的可分闭包。有限可分扩张$L/F$有本原元素$\beta$，于是$K=F(\alpha,\beta)$。原笔记本原元素定理允许有限个代数生成元中至多一个不预设可分；这里$\beta$可分，所以再次应用该定理得$K/F$单扩张。
''','需要原笔记中允许一个不可分生成元的本原元素定理，而不只是有限可分版本。','c7primitive,c7pure,ex7:35,ex7:1')
add(38,'代数单扩张的中间域','以极小多项式的系数生成子域，再比较两个次数。',r'''
令$L_0=F(a_1,\ldots,a_r)\subseteq L$。$g\in L_0[X]$且$g(\theta)=0$；它在$L[X]$中不可约，故在较小的$L_0[X]$中也不可约。因此
\[
[K:L_0]=[L_0(\theta):L_0]=r=[L(\theta):L]=[K:L].
\]
塔式给出$[K:L_0]=[K:L][L:L_0]$，故$[L:L_0]=1$，即$L=L_0$。

设$f$为$\theta$在$F$上的首一极小多项式。每个中间域$L$对应的$g$均为$f$在$K[X]$中的首一因子。将$f$在$K[X]$中分解为有限多个首一不可约因子的幂，首一因子由每个指数的有限种选择确定，所以只有有限多个。由上段，$g$又唯一确定$L$，因此中间域只有有限多个。
''','系数生成的域等于中间域，需用不可约性和塔式证明。','c7simpledeg,c7tower,c4ufd')
add(39,'有限多个中间域推出单扩张',r'无限域上比较$\alpha+c\beta$生成的域，再用最大次数；有限域另论。',r'''
先设$F$无限。对每个$c\in F$，令$L_c=F(\alpha+c\beta)$。中间域只有有限多个，而$c$有无限种取值，故存在$c\ne d$使$L_c=L_d$。于是该域含有
\[
\beta=\frac{(\alpha+c\beta)-(\alpha+d\beta)}{c-d},\qquad
\alpha=(\alpha+c\beta)-c\beta.
\]
它既包含$F(\alpha,\beta)$，又包含于后者，所以$F(\alpha,\beta)=L_c$为单扩张。

进一步，所有$F(a)$，$a\in K$，也只有有限多个，且因$a$代数，其次数均有限。选取其中次数最大的一个$F(\alpha)$。任取$\beta\in K$，上段表明$F(\alpha,\beta)=F(\gamma)$。由最大性及包含关系，
\[
[F(\alpha):F]\le[F(\gamma):F]\le[F(\alpha):F].
\]
故$F(\gamma)=F(\alpha)$，$\beta\in F(\alpha)$。于是$K=F(\alpha)$。

若$F$为有限域，每个$F(a)$都是有限集合。因这样的子域只有有限多个，且$K=\bigcup_{a\in K}F(a)$，$K$也是有限域。取$K^*$的生成元$\theta$，则$F(\theta)$包含$K$的每个非零元素，故等于$K$。这也证明了第二个结论在有限基域情形成立。
''','不能未经说明把代数扩张当作有限扩张；最大次数论证补足了这一点。','c7finitefield,c7tower,ex7:3')
add(40,'单扩张的中间域仍为单扩张','代数情形衔接前两题；超越情形证明有理函数域的中间域定理。',r'''
若$K/F$代数，由\exref{7}{38}，$K/F$只有有限多个中间域，故$L/F$亦只有有限多个中间域。由\exref{7}{39}，$L/F$为单扩张。

以下处理原题没有排除的超越情形，给出所需证明。写$K=F(t)$，$t$在$F$上超越。$L=F$时可写$L=F(0)$；设$L\ne F$。对非恒定有理函数$u=P(t)/Q(t)$，取互素的$P,Q\in F[t]$，定义其次数为$\max(\deg P,\deg Q)$。在$L\setminus F$中选取此次数最小的$u$，记其次数为$m>0$。

令
\[
R(X)=P(X)-uQ(X)\in L[X].
\]
$\deg_X R=m$：最高次项若抵消会使$u$等于$F$中的系数之比，与$u\notin F$矛盾。且$R(t)=0$，故$t$在$L$上代数。令$f\in L[X]$为其首一极小多项式，$n=\deg f\le m$。我们证明$n=m$。

设$n<m$。在$F[t,X]$中考虑
\[
D(t,X)=P(X)Q(t)-P(t)Q(X).
\]
视为$F[t]$上的$X$多项式，$D$为本原多项式。说明如下：写$P(X)=\sum p_jX^j,Q(X)=\sum q_jX^j$。因$P,Q$不成比例，存在$i,j$使$p_iq_j-p_jq_i\ne0$。若某个$h(t)$整除$D$的所有系数$p_jQ(t)-q_jP(t)$，对上述两系数作线性组合可知$h$同时整除$P(t),Q(t)$，故由互素性$h$为单位。

因$f\mid R$，在商域$F(t)[X]$中有一个次数分别为$n,m-n$的分解。将两个因子通分并除去各自的系数公因子，由高斯引理，得到
\[
D(t,X)=cA(t,X)B(t,X),\qquad c\in F^*,
\]
其中$A,B\in F[t,X]$对$X$本原，$A$在$F(t)[X]$中与$f$相伴，且$\deg_X A=n,\deg_X B=m-n>0$。常数$c$属于$F^*$的理由是$D,A,B$均本原，比较内容后两边的比例因子只能为$F[t]$的单位。

将$A$除以其$X$首项系数得到$f$。$f$至少有一个系数不属于$F$，否则非零的$f\in F[X]$会以超越元$t$为根。这个非常数系数属于$L$，是$A$的两个系数之比；约分后的有理函数次数至多为$\deg_t A$。由$m$的最小性，
\[
m\le\deg_t A.
\]
另一方面，$\deg_t D=m$，其理由与$\deg_XR=m$相同：$P,Q$不成比例，最高次$t$项不可能作为$X$多项式恒等消失。把乘积视为$F[X][t]$中的乘积，次数相加，所以
\[
m=\deg_t D=\deg_t A+\deg_t B.
\]
因此$\deg_t B=0$，即$B\in F[X]$为非常数多项式。

取$B$的一个不可约因子$b\in F[X]$，在扩域中取其根$\eta$。由$b(X)\mid D(t,X)$，得到
\[
P(\eta)Q(t)-Q(\eta)P(t)=0.
\]
$P,Q$的上述非零二阶系数行列式在扩域中仍非零，所以该恒等式迫使$P(\eta)=Q(\eta)=0$。但互素多项式满足贝祖等式$UP+VQ=1$，代入$\eta$矛盾。因此$n<m$不可能，$n=m$。

最后，$t$在$F(u)$上也满足$m$次方程$R$，所以
\[
m=[F(t):L]\le[F(t):F(u)]\le m.
\]
由塔式$[F(t):F(u)]=[F(t):L][L:F(u)]$，得$[L:F(u)]=1$，故$L=F(u)$。超越情形也得证。
''','本题未写“代数”，故需包括超越单扩张；后半证明为本册补写。','c7simple,c7tower,c4gauss,ex7:38,ex7:39')
add(41,'有理高斯域的范数群','先写出范数，再用第四章两平方和判据描述像。',r'''
对$z=x+yi\in\Q(i)$，$x,y\in\Q$，乘法映射在基$1,i$下的矩阵及范数为
\[
\begin{pmatrix}x&-y\\y&x\end{pmatrix},\qquad N_\Q^{\Q(i)}(z)=x^2+y^2.
\]
因此非零元的范数为正有理数。对素数$\ell$，记$v_\ell(r)$为正有理数$r$的分解中$\ell$的整数指数（分母中的指数取负）。所求群为
\[
\left\{r\in\Q_{>0}:v_\ell(r)\text{为偶数，对每个素数 }\ell\equiv3\pmod4\right\}.
\]
证明这一描述。若$r=x^2+y^2$，通分写成$r=(a^2+b^2)/d^2$，$a,b,d\in\Z,d\ne0$。由\exref{4}{18}，整数$a^2+b^2>0$中每个$\ell\equiv3\pmod4$的指数为偶数，减去分母的偶指数后仍为偶数。

反之，将$r=A/B>0$写成正整数的既约分数。若上述指数条件成立，因$\gcd(A,B)=1$，每个$\ell\equiv3\pmod4$在$A,B$中的指数均为偶数，故在$AB$中也是偶数。再次由\exref{4}{18}，有$AB=a^2+b^2$。于是
\[
r=\frac{AB}{B^2}=\left(\frac aB\right)^2+\left(\frac bB\right)^2
=N_\Q^{\Q(i)}\left(\frac aB+\frac bB i\right).
\]
所写集合确为乘法群，因各$v_\ell$在乘法下相加、取逆时变号，偶数条件保持。
''','范数像并非全部正有理数，例如3不是像。','c7norm,ex4:18')
add(42,'有限域范数的满射性','直接计算一个乘法群生成元的范数及其阶。',r'''
取$K^*$的生成元$\zeta$，其阶为$p^n-1$，且$K=F_p(\zeta)$。由弗罗贝尼乌斯轨道论证，$\zeta$的全部共轭根为$\zeta,\zeta^p,\ldots,\zeta^{p^{n-1}}$。根据原笔记单扩张范数的共轭乘积公式，
\[
N_{F_p}^K(\zeta)=\prod_{j=0}^{n-1}\zeta^{p^j}
=\zeta^s,\qquad s=1+p+\cdots+p^{n-1}=\frac{p^n-1}{p-1}.
\]
$\zeta^s$的阶为$(p^n-1)/s=p-1$。范数按定义属于$F_p$，且非零，因此$\zeta^s$生成$F_p^*$。范数的乘法性给出$N(\zeta^k)=N(\zeta)^k$，故每个$F_p^*$中的元素均为范数。反向包含由范数的定义成立，所以$N_{F_p}^K(K^*)=F_p^*$。$p=2$时$p-1=1$，同一计算给出平凡目标群。
''','只需计算一个生成元的像，不必使用伽罗瓦对应。','c7finitefield,c7frobenius,c7norm,c7normconjugate,ex7:22')
add(43,'复数域到实数域的范数群','以实基$1,i$计算乘法映射的行列式。',r'''
任取$z=a+bi\in\C$，$a,b\in\R$。按原笔记的定义，$N_\R^\C(z)$为乘法映射$T_z(w)=zw$作为$\R$线性变换的行列式。由$i^2=-1$，有
\begin{align*}
T_z(1)&=a\cdot1+b\cdot i,\\
T_z(i)&=-b\cdot1+a\cdot i.
\end{align*}
依次取这两个像在实基$1,i$下的坐标作为第一列和第二列，所得矩阵为
\[
\begin{pmatrix}a&-b\\b&a\end{pmatrix},
\]
故$N_\R^\C(z)=a\cdot a-(-b)b=a^2+b^2$。若$z\ne0$，至少一个实系数非零，所以该值严格大于0，得到$N_\R^\C(\C^*)\subseteq\R^+$。

反之，对任意$r>0$，实数$\sqrt r$为非零复数，且$N_\R^\C(\sqrt r)=(\sqrt r)^2=r$。因此$\R^+\subseteq N_\R^\C(\C^*)$，两边相等。
''','范数的定义是乘法映射的行列式；本例由此得到模的平方。','c7norm')
