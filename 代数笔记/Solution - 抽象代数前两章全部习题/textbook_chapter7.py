"""《代数学引论》第三版第七章原题，书页242--245。"""
QUESTIONS={}
def q(n,page,text,end=None):QUESTIONS[n]=dict(book_page=page,pdf_page=page+10,end_book_page=end or page,text=text.strip())
q(1,242,r'''设$K/F$为一个有限域扩张，且$[K:F]=p$为一素数。证明：任一元素$\alpha\in K\setminus F$在$F$上生成$K$，即$K=F(\alpha)$。''')
q(2,242,r'''设$K/F$为一有限扩张，$\alpha\in K$是$F$上一个$n$次元素，证明$n\mid[K:F]$。''')
q(3,242,r'''设$L,M$为域$K$的两个子域，$K$中包含$L$和$M$的一切子域的交叫做子域$L$和$M$在$K$中的复合域，记作$LM$。证明：
\begin{enumerate}[label=(\roman*)]
\item 设$L\cap M=F$，若$L$和$M$分别由子集$S$和$T$在$F$上生成，即$L=F(S)$、$M=F(T)$，则$LM=F(S\cup T)$。
\item 若$L$由子集$S$在$F$上生成，则$LM=M(S)$。
\item $LM\supseteq L\cup M$。在什么条件下等号成立？
\end{enumerate}''')
q(4,242,r'''设$K$为$F$上域扩张。证明：如果$u\in K$是$F$上代数元而且次数为奇数，则$u^2$也是$F$上奇次代数元而且$F(u)=F(u^2)$。''')
q(5,242,r'''证明：若$x^n-a\in F[x]$不可约，则对于任一正整数$m\mid n$，$x^m-a$在$F$上也不可约。''')
q(6,242,r'''求下列扩域的一基：
\begin{enumerate}[label=(\roman*)]
\item $K=\Q(\sqrt2,\sqrt3)$；
\item $K=\Q(\sqrt3,\sqrt{-1},\omega)$，其中$\omega=\tfrac12(-1+\sqrt{-3})$。
\end{enumerate}''')
q(7,242,r'''证明在$\Q(\sqrt{-1})$和$\Q(\sqrt2)$之间不存在在$\Q$同构。''')
q(8,242,r'''设$L$和$M$为域扩张$K/F$中的中间域。证明：
\begin{enumerate}[label=(\roman*)]
\item $[LM:F]$有限当且仅当$[L:F]$和$[M:F]$都有限；
\item $[LM:F]\le[L:F][M:F]$；
\item 若$[L:F]$与$[M:F]$互素，则(ii)中等式成立；
\item 若$L/F$和$M/F$都是代数的，则$LM/F$也是代数的。
\end{enumerate}''')
q(9,242,r'''证明：若$K/F$是一个代数扩张，则$K$的任一个$F$自同态是一个$F$自同构。''')
q(10,242,r'''决定下列多项式在有理数域上的分裂域：
\begin{enumerate}[label=(\roman*)]
\item $f(x)=x^4-2$；
\item $f(x)=x^3-2x-2$；
\item $f(x)=x^3-3x-1$。
\end{enumerate}''',243)
q(11,243,r'''决定$x^{p^e}-1$（$e\ge1$）在特征$p$的素域$F_p=\Z/(p)$上的分裂域。''')
q(12,243,r'''决定$x^6+2x^3+2$在$F_3=\Z/(3)$上的分裂域。''')
q(13,243,r'''设$E$是多项式$f(x)\in F[x]$在$F$上的分裂域，$K$为$E/F$的一个中间域，证明$E$也是$f(x)$在$K$上的分裂域。''')
q(14,243,r'''设$F\subset K\subset L$是代数扩张链。如果$L/K$和$K/F$都是正规的，问$L/F$是否是正规的？''')
q(15,243,r'''证明：若域扩张$E/F$的中间域$K$在$F$上正规，则$K$关于$E/F$是稳定的，即对于$E$的任一个$F$自同构$\sigma$恒有$\sigma(K)=K$。''')
q(16,243,r'''设$E/F$为有限正规，$K$为它的中间域。证明：$K$在$F$上正规的充要条件是$K$关于$E/F$是稳定的。''')
q(17,243,r'''设$K,L$是域扩张$E/F$的两个中间域。证明：如果$K/F$和$L/F$都正规，则复合域$KL$和$K\cap L$在$F$上都正规。''')
q(18,243,r'''设$K,L$是域扩张$E/F$的两个中间域。证明：如果$K/F$正规，则$KL$在$L$上正规。''')
q(19,243,r'''设$E/F$为有限正规扩张，$f(x)\in F[x]$在$F$上不可约。证明：
\begin{enumerate}[label=(\roman*)]
\item $f(x)$在$E$上分解成次数相等的不可约多项式$f_1(x),f_2(x),\ldots,f_r(x)$的同方幂的乘积，即
\[
f(x)=[f_1(x)f_2(x)\cdots f_r(x)]^{p^e},\qquad e\ge0,
\]
其中$f_i(x)$（$1\le i\le r$）为两两互不相伴的不可约多项式。而且当$F$的特征为$0$时，$e=0$；当$F$的特征为素数$p$时，$e\ge0$。（设$f(x)$的首项系数为$1$。）
\item 设$E$的全部$F$自同构组成的群记作$G$。令$H=\{\sigma\in G\mid f_1^\sigma(x)=f_1(x)\}$（当然取$f_1(x)$的首项系数为$1$）。于是，令
\[
G=\sigma_1H\cup\sigma_2H\cup\cdots\cup\sigma_{r'}H,\qquad\sigma_1=1,
\]
则有
\[
f(x)=\left[\prod_{i=1}^{r'}f_1^{\sigma_i}(x)\right]^{p^e}.
\]
从而$r'=r$。
\end{enumerate}''')
q(20,243,r'''设$E/F$为一个有限正规扩张，$G$表示$E$的全部$F$自同构组成的群。证明：
\begin{enumerate}[label=(\roman*)]
\item 令$L=\{\alpha\in E\mid\sigma(\alpha)=\alpha,\text{ 对所有的 }\sigma\in G\}$，则$L$是$E$的子域，包含$F$而且$L$是$F$上的纯不可分扩张。$L$叫做$G$的不动子域。
\item 用$K$表示$F$在$E$内的可分闭包，则$K$在$F$上正规。
\item $E=LK$，$L\cap K=F$。
\item 用$G'$表示$K$的全部$F$自同构组成的群，则$G'\cong G$。
\end{enumerate}
对每个$\sigma\in G$，$\sigma$在$K$上诱导出$K$的一个$F$自同构$\sigma'$。于是映射$\sigma\mapsto\sigma'$给出$G$到$G'$的同构。''',244)
q(21,244,r'''\begin{enumerate}[label=(\roman*)]
\item 构造一个$9$个元素的域并给出加法和乘法表。
\item 构造一个$8$个元素的域并给出加法和乘法表。
\end{enumerate}''')
q(22,244,r'''设$F_p=\Z/(p)$，$p$为素数，$f(x)\in F_p[x]$为一个$n$（$n\ge1$）次不可约多项式，$P_n(x)$表示$F_p[x]$中首项系数为$1$的$n$次不可约多项式全体的乘积。证明：
\begin{enumerate}[label=(\roman*)]
\item $f(x)\mid(x^{p^m}-x)$当且仅当$n\mid m$；
\item $(x^{p^n}-x)\mid(x^{p^m}-x)$当且仅当$n\mid m$；
\item $x^{p^n}-x=\prod\limits_{d\mid n}P_d(x)$；
\item $P_n(x)=\prod\limits_{d\mid n}(x^{p^d}-x)^{\mu(n/d)}$，其中$\mu(n)$为默比乌斯函数；
\item $F_p$上$n$次不可约多项式（互不相伴）的个数等于
\[
N_n=\frac1n\sum_{d\mid n}\mu\left(\frac nd\right)p^d.
\]
\end{enumerate}''')
q(23,244,r'''证明$x^{2^n}+x+1$当$n\le2$时在$F_2$上不可约，当$n>2$时可约。''')
q(24,244,r'''证明有限域的每个元素可表成两个元素的平方和。''')
q(25,244,r'''证明：若$L/K$是纯不可分扩张而且$K/F$是纯不可分扩张，则$L/F$也是纯不可分扩张。''')
q(26,244,r'''设在一域扩张$K/F$中元素$\alpha$和$\beta$分别是$F$上可分元素和纯不可分元素。证明：
\begin{enumerate}[label=(\roman*)]
\item $F(\alpha,\beta)=F(\alpha+\beta)$；
\item 当$\alpha\ne0,\beta\ne0$时，$F(\alpha,\beta)=F(\alpha\beta)$。
\end{enumerate}''')
q(27,244,r'''设域$F$的特征为素数$p$。证明：若$a\in F$但$a\notin F^p$，则$x^{p^e}-a$（$e\ge1$）在$F$上不可约。''')
q(28,244,r'''设域$F$的特征为素数$p$。证明：
\begin{enumerate}[label=(\roman*)]
\item 若多项式$f(x)\in F[x]$不可约而且$f(x)$的次数与$p$互素，则$f(x)$在$F$上可分。
\item 若有限扩张$K/F$的次数$[K:F]$与$p$互素，则$K/F$是可分扩张。
\end{enumerate}''')
q(29,244,r'''设域$F$的特征为素数$p$，$K$为$F$的扩域。证明：$K$的元素$\alpha$在$F$上是代数的而且可分的充要条件是$F(\alpha)=F(\alpha^{p^n})$对所有$n\ge1$都成立。''')
q(30,244,r'''证明：一个有限扩张$K/F$纯不可分的充要条件是$K/F$到$K$的正规闭包$E/F$的$F$嵌入只能是恒等嵌入。''')
q(31,244,r'''设$F_p[x,y]$是$F_p$上的二元多项式环，$K=F_p(x,y)$表示$F_p[x,y]$的商域。令$K^p=F$。证明：
\begin{enumerate}[label=(\roman*)]
\item $F=F_p(x^p,y^p)$；
\item $K$不是$F$上的单扩张；
\item 在$K$与$F$之间存在无穷多个中间域。
\end{enumerate}''')
q(32,244,r'''利用$\S6$的公式，证明分圆多项式$\Phi_n$有如下性质：
\begin{enumerate}[label=(\roman*)]
\item 设$n=p_1^{r_1}\cdots p_s^{r_s}$，$p_i$为不同素数，$r_i\ge1$，则
\[
\Phi_n(x)=\Phi_{p_1\cdots p_s}\left(x^{p_1^{r_1-1}\cdots p_s^{r_s-1}}\right);
\]
\item 设$n$为奇数，则$\Phi_{2n}(x)=\Phi_n(-x)$；
\item 设$p$为素数且$p\nmid n$，则$\Phi_{pn}(x)=\Phi_n(x^p)/\Phi_n(x)$。
\end{enumerate}''',245)
q(33,245,r'''设$\zeta$为复数域中一个本原$n$次单位根，证明$[\Q(\zeta+\zeta^{-1}):\Q]=\tfrac12\varphi(n)$（假定$n>2$）。因而$\Q(\zeta+\zeta^{-1})$是$\Q(\zeta)$的最大实子域。''')
q(34,245,r'''设域$F$的特征为素数$p$，$K/F$为一代数扩张。证明：对于每个元素$\alpha\in K$，存在一个适当的方幂$\alpha^{p^r}$使得$\alpha^{p^r}$在$F$上可分。当$[K:F]=n<\infty$时，有$r\le\log n/\log p$。''')
q(35,245,r'''设域$F$的特征为素数$p$，$K/F$为一个代数扩张。$K^{p^r}$表示集合$\{\alpha^{p^r}\mid\alpha\in K\}$。证明：若$[K:F]<\infty$，则存在一个适当的正整数$r$使得$F(K^{p^r})$在$F$上可分而且是$F$在$K$中的可分闭包。''')
q(36,245,r'''设$K/F$为有限扩张。证明：若$K/F$为单扩张，则域特征$\chi(F)=0$或者$\chi(F)=p>0$，而且$[K:F(K^p)]\le p$。''')
q(37,245,r'''设$K/F$为有限扩张。证明：若域特征$\chi(F)=0$或者$\chi(F)=p>0$，而且$[K:F(K^p)]\le p$，则$K/F$是单扩张。''')
q(38,245,r'''设$K/F$为一个代数单扩张。令$K=F(\theta)$，设$L$为$K/F$的任一中间域。证明：$\theta$在$L$上的极小多项式$g(x)=x^r+a_1x^{r-1}+\cdots+a_r$的系数$a_1,\ldots,a_r$在$F$上生成的子域$F(a_1,\ldots,a_r)$就是$L$。并由此进一步证明，代数单扩张$K/F$只有有限多个中间域。''')
q(39,245,r'''设$F$为一个无限域，$K/F$为一个代数扩张。证明：若$K/F$只有有限多个中间域，则对于任意元素$\alpha,\beta\in K$，$F(\alpha)$和$F(\beta)$在$K$内的复合域仍然是$F$上的一个单扩张。由此进一步证明，若代数扩张$K/F$只有有限多个中间域，则$K/F$是一个单扩张。''')
q(40,245,r'''证明单扩张$K/F$的中间域$L/F$是一个单扩张。''')
q(41,245,r'''设$F=\Q(\sqrt{-1})$。试决定$F$到$\Q$的范数群
\[
N_{\Q}^{F}(F^*)=\{N_{\Q}^{F}(\alpha)\mid\alpha\in F^*\}
\]
（参看第四章习题18）。''')
q(42,245,r'''设$K=GF(p^n)$。直接证明$K$到子域$F_p$的范数群$N_{F_p}^{K}(K^*)=F_p^*$。''')
q(43,245,r'''证明复数域$\C$到实数域$\R$的范数群$N_{\R}^{\C}(\C^*)=\R^+=\{\alpha\in\R\mid\alpha>0\}$。''')
