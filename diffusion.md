# Smoothing positive Plummer layers with a controlled density error

This lemma uses only the normalized layer representation. In particular no smoothness of a minimizing measure is assumed. The diffusion below is an auxiliary device on layer parameters, unrelated to the dynamics of the cluster.

## 1. Statement and conventions

Write
$$
 t(x)=\log(x/\sqrt{1-x^2}),\qquad x=X(t),\qquad
 \sigma(x)=X'(t)=x(1-x^2),\qquad P(t)=x^5(1-x).
$$
Here and below derivatives with respect to $t$ are in this coordinate, including near both endpoints. Put $e=1-E$. We use **unnormalized** layers and denote the mixture by
$$
 K(t;E,w)=\sqrt{(x-E)_+}-\sqrt{(x-E-w e^{2t})_+},\qquad
 D_\mu(t)=\int K(t;E,w)\,d\mu(E,w).
$$
In this formula $e^{2t}=\exp(2t)$. The corresponding probability weight is $dm=\sqrt{1-E}\,d\mu$, when $D_\mu(+\infty)=1$. The cost is $\int d\mu/\sqrt{1-E}$. A layer for which the second term vanishes identically is recorded as isotropic, $w=\infty$. Otherwise denote the two roots of $x-E-w x^2/(1-x^2)=0$ by $l<r$ and write
$$
 u=t(E),\quad y=t(l),\quad z=t(r),\quad d=z-y.
$$
Root conditions below apply to the angular part only.

Suppose that an approximating sequence has density $B_j+D_{\mu_j}$, where the parameters of each $\mu_j$ are in a compact subset of $0<E<1,\ 0<w\le\infty$. This compact set need not be uniform in $j$. Assume the following estimates.

1. The measures are positive, have uniformly bounded costs, and $D_{\mu_j}\le Cx^5$. The exact central normalization is $B_j(+\infty)+D_{\mu_j}(+\infty)=1$. For some $\epsilon_j\to0$,
$$
   |B_j+D_{\mu_j}-x^5|\le\epsilon_j P(t),\qquad
   |\partial_t^2 B_j|\le C P(t).
$$
   Here $B_j$ is a bounded smooth background of bounded central value that will be left unchanged.
2. Uniformly for $q\ge 1/2$, $m_j\{r\ge q\}\le C(1-q)$. For each $c>0$ small,
$$
   \lim_{\delta\downarrow0}\limsup_{j\to\infty}
   \sup_{x\ge c}
   \frac{m_j\{|z-t(x)|<\delta,\ d\ge c\}}{1-x}=0. \tag{1}
$$
**Lemma.** For $h\downarrow0$, taking $j$ sufficiently large as a function of $h$, there are positive mixtures $\widetilde\mu$ with smooth compactly supported densities in $(E,w)$ and a smooth compactly supported isotropic part in $E$. Their cost is at most the original cost of $\mu_j$ plus $o(1)$. For some real $b=O(h^2)$, and an arbitrarily small second scale $\delta$ chosen after $h,j$,
$$
 B_j+D_{\widetilde\mu}-(1+b)X^5=R^{(h)}+S^{(\delta)},\qquad
 \|R^{(h)}\|_h=o(h^{3/2}),\quad
 \|S^{(\delta)}\|_\delta=O_{h,j}(\delta^{7/4}),\qquad
 \|f\|_s=\max_{0\le k\le2}\sup_t
 \frac{s^k|\partial_t^k f(t)|}{P(t)}. \tag{2}
$$
In particular the entire new mixture can be divided by $1+b$. The two error terms are used separately in bounds on linear Abel inverses, with $\delta$ so small that $O_{h,j}(\delta^{1/4})=o(1)$. Endpoint smoothness for the inverse is needed only for the sum. Smoothness of a compactly supported density here means smoothness after extension by zero, and its support can be taken away from the repeated-root locus. All estimates concerning $\mu_j$ prior to the last approximation are uniform in the cutoffs. The last approximation is made separately at each fixed $h,j$.

## 2. Common variances at three moving edges

On the two-root region there are exact identities
$$
 E=\frac{lr(1+lr)}{l+r},\qquad
 w=\frac{(1-l^2)(1-r^2)}{l+r},\qquad
 U(t)=X(t)-E-w\exp(2t)
 =\frac{(x-l)(r-x)(x+\tau)}{1-x^2},\quad
 \tau=\frac{1+lr}{l+r}.
$$
Write $A=u_y$, $B=u_z$, where $u$ is obtained from the displayed formula for $E$. Both are positive. The strict triangle inequalities
$$
 |A-B|<1<A+B
$$
permit a diffusion with second-order coefficients $1,1,1$ at $y,z,u$. In the $(y,z)$ coordinates the matrix has diagonal 1 and off-diagonal
$$
 \xi=(1-A^2-B^2)/(2AB).
$$
We use the convention that the local covariance per unit time is **twice** the second-order coefficient matrix. Write $C(f,g)$ for the corresponding bilinear form on differentials, with $C(y,z)=\xi$.

Here is a verification of the triangle inequalities. Put $p=lr,\ s=l+r,\ v=(s/(1+p))^2,\ H=4p/(1+p)^2$, so $H<v<1$. Divide the three lengths $E_l\sigma(l),E_r\sigma(r),\sigma(E)$ by $E$, obtaining $a_1,a_2,a_3$. Direct differentiation gives
$$
 a_1+a_2=1+p-p(1+p)v>1-p^2>a_3=1-p^2/v,\qquad
 |a_1-a_2|=(1+p)\sqrt{1-H/v}(1+pv).
$$
The logarithmic derivative of $|a_1-a_2|/a_3$ with respect to $v$ is
$$
 \frac{H}{2v(v-H)}+\frac{p}{1+pv}-\frac{p^2}{v(v-p^2)}>0 .
$$
Indeed $H(1+p^2)\ge2p^2$ follows from $2\ge p+p^3$, and hence $H(v+p^2)\ge2p^2 v$. The ratio is 1 at $v=1$. This proves the assertions.

The following elementary uniformity facts will be useful. With $\chi=\log w$,
$$
 \chi_y=-2l^2-\frac{l(1-l^2)}{l+r},\qquad
 \chi_z=-2r^2-\frac{r(1-r^2)}{l+r}.
$$
Thus $C(\chi,\chi)$ and all covariances between $u,y,z,\chi$ are bounded. The derivatives of $u$ of positive order in $y,z$ are uniformly bounded, also with $y,z$ reversed. For example use
$$
 1-E=(1-l)+l^2(1-r^2)/(l+r)
$$
and the product and quotient rules for bounded logarithmic derivatives of the positive factors and sums. Likewise $\chi$ has bounded derivatives of positive order. If $d\le1$, then $l,r,E$ and also $1-l,1-r,1-E$ are pairwise comparable within each triple. Here $A,B$ are bounded below by positive constants by the formulas $E_l=r^2(1+2lr+l^2)/(l+r)^2$ and its symmetric companion. Thus derivatives of $\xi$ are uniformly bounded in this region.

## 3. Generator, stopping and occupation bounds

Choose the generator $L$ with the above second-order part by specifying its first-order coefficients in $(E,w)$ coordinates,
$$
 LE=0,\qquad Lw=-2 C(w,y).
$$
These coordinates are nonsingular for $l<r$, since the roots are simple. The coefficients are smooth in the open two-root region. Run the diffusion until the roots meet. At that time replace the layer by an isotropic one with the same $E$, and thereafter use $L=\sigma(E)^2\partial_{EE}$. Start isotropic layers by this same rule. In particular $Lu=-\sigma'(E)$ is bounded at all times. This construction uses the usual local existence theorem for smooth stochastic differential equations, with the following bounds ruling out any finite escape other than meeting.

Write $V_q=w\exp(2q)$ for $q=y,z$, $\gamma=C(\chi,y)$, $\gamma_z=C(\chi,z)$. Applying the generator to $U(q)=0$, including the mixed term, gives the root drifts
$$
 Ly=\frac{2\gamma V_y-U''(y)}{U'(y)},\qquad
 Lz=\frac{(4\gamma_z-2\gamma)V_z-U''(z)}{U'(z)}. \tag{3}
$$
Primes on $U$ differentiate its argument at fixed parameters. If $d\ge1$, then $U'(y)=l(r-l)(l+\tau)\asymp\sigma(l)$ and $-U'(z)=r(r-l)(r+\tau)\asymp r-E$. Here and below $\asymp$ means two inequalities with absolute positive constants. These comparisons follow from $r-l\asymp r(1-l^2)$ when $d\ge1$, using $X(t)=\exp(t)/\sqrt{1+\exp(2t)}$. Both drifts are bounded in this case.

For $d\le1$, the drifts are respectively $k/d+O(1)$ and $-k/d+O(1)$, with $0\le k\le C$, uniformly also as $r$ tends to an endpoint. To see this, divide both numerators and denominators in (3) by $\sigma(r)$ and expand at $y=z$ keeping $z$ fixed. All normalized factors have uniformly bounded derivatives by the preceding formulas. The two denominators have opposite linear terms with absolute slope $(1+3r^2)/2$. The numerators agree at the diagonal. There $A=B$, $S=A+B=\sigma(r)(1+3r^2)/(2\sigma(E))\ge1$, and $C(u,y)=1/S$. Differentiating $E+w\exp(2y)=X(y)$ in the covariance form gives $\gamma V_y=U'(y)-\sigma(E)C(u,y)$. Therefore the common unnormalized numerator is $2\sigma(E)(S-1/S)\ge0$. This also shows that $Ly+Lz$ is bounded and $Ly\ge-C,\ Lz\le C$.

For clarity, take the hitting time of the diagonal to be $\zeta$. Until $\zeta$, the midpoint has bounded drift, and the gap has drift bounded above and bounded in absolute value by $C(1+1/d)$. Up to time $s$, the change in gap is bounded by $C(\sqrt{s}+s)$ plus a constant times the supremum of the absolute martingale parts. For the possible decrease use the drift bound until the first time the gap falls below $\sqrt{s}$. After that time its further decrease from that threshold is at most $\sqrt{s}$. The possible increase uses the upper drift bound. This argument on compact stopping sets, together with bounded quadratic variation rates, gives finite limiting coordinates at every finite exit. Indeed the total absolute drift integrals are bounded by the same estimate, using the one-sided drift bounds and the changes of the coordinates. The limit on a finite exit must be on the diagonal. The continuous layer at that point is the isotropic one.

Let $T$ be an independent exponential time of mean $h^2$, and let $W$ be the maximal absolute change of any of $u,y,z$ up to $T$, using $T\wedge\zeta$ for the last two. Constants below are independent of the initial parameter. For small $h$,
$$
 \Pr(W>L)\le C\exp(-c L/h). \tag{4}
$$
For $L\ge C_0h$, stop first at deterministic time $c_0hL$, choosing $c_0$ small and $C_0$ large. Use the preceding displacement bound and the exponential maximal inequality for continuous martingales of bounded quadratic variation rate, plus $\Pr(T>c_0hL)$. The bounded range of smaller $L$ follows by increasing $C$.

For $u_T$ and the surviving root subprobabilities $\Pr(y_T\in\cdot,T<\zeta)$ and $\Pr(z_T\in\cdot,T<\zeta)$ the marginal densities are bounded by $C/h$. Here is an occupation estimate using only Itô's formula. For an interval $I$ choose a smooth nonnegative majorant of its indicator with integral at most $2|I|$ and take a twice antiderivative whose first derivative is bounded by $2|I|$. Apply Itô's formula to this function of the coordinate, stopped at $T\wedge\zeta$ for a root and $T$ for $u$. The second order coefficient is one. Thus the expected time in $I$ up to stopping is bounded by $2|I|$ times the sum of the expected displacement and the expected total absolute drift, at most $Ch|I|$. The drift estimate follows from the one-sided bounds for each root and the preceding stopped displacement and martingale estimates. By independence and exponential sampling, division by $h^2$ gives the subprobability bound. In particular, for $I=\{0<z_T-t<1,\ T<\zeta\}$,
$$
 {\bf E}\big[{\bf1}_{I,\ W>L}(z_T-t)^{-1/2}\big]
 \le C h^{-1/2}\exp(-c' L/h). \tag{5}
$$
This follows by splitting at distance $h\Pr(W>L)$ from $t$ and applying the density and probability bounds on the two pieces. The same bounds hold conditionally on every initial layer.

## 4. The commutator

Define $F=(\partial_t^2-L)K$ in distributions in $t$, and $a=\sigma^2$. Put $v=w\exp(2t)$, $\alpha=C(E,\chi),\ \beta=C(\chi,\chi)$. For the first square root this operation gives
$$
 F_0=\tfrac14\sqrt{(x-E)_+}\,Q_0(x,E),\qquad
 Q_0(x,E)=\frac{a(E)-a(x)+(x-E)a'(x)}{(x-E)^2}.
$$
The quotient extends as a polynomial. For the subtracted square root it gives zero outside $y<t<z$ and
$$
 F_1=\frac{N}{4U^{3/2}},\qquad
 N=a(E)+2\alpha v+\beta v^2-U'^2+2U(U''-2\gamma v) \tag{6}
$$
inside. In particular $F=F_0-F_1$. To verify the cancellation of distributional singularities, at each root $q$ the first three terms sum to $U'(q)^2$ by $C(q,q)=1$. At $y$ also $N'(y)=0$, because $\alpha+\beta V_y=U'(y)\gamma$. Thus only an integrable inverse square root at $z$ can remain. Equivalently factor the layer locally as a smooth amplitude times the positive-part square root of signed distance to a simple root. The second derivatives of the square root cancel by the matching variance, and its first derivative is locally integrable. This verifies (6) as a distribution, without a point mass.

Here are estimates sufficient for the resolvent argument. Write $J(t)={\bf1}_{\{0<z-t<1,\ y<t\}}\sqrt{\min(d,1)}/\sqrt{z-t}$, zero on isotropic layers. For absolute constants and a bounded nonnegative function $\omega(r)\to0$ as $r\downarrow0$,
$$
\begin{split}
 |F(t)|&\le C K(t)+ C\sqrt r\,\omega(r)J(t)+C\sqrt r\,{\bf1}_{0<z-t<1} &&(x\le1/2),\\
 |F(t)-F_0(+\infty)|
 &\le C(1-x)/\sqrt e+C\sqrt e\,{\bf1}_{r\ge x}
             +C\sqrt e\,J(t) &&(x\ge1/2). \tag{7}
\end{split}
$$
The last term of the first line will be treated as a bounded local term. Terms involving $r$ vanish on isotropic layers.

We supply details of the uniform estimates. The constants can be changed on regions separated from both endpoints.

* For $d\le1,\ y<t<z$, the factorization of $U$ gives
  $U\asymp \sigma(r)(t-y)(z-t)$. The first three $t$-derivatives of $N$ are bounded by $C\sigma(r)^2$, since $v\le r-E\le C\sigma(r)$, $|\alpha|\le C\sigma(E)$, and $x,l,r,E$ have comparable endpoint distances. The double zero at $y$ and simple zero at $z$ give
  $|N|\le C\sigma(r)^2(t-y)^2(z-t)$
  by the divided-difference mean value theorem. Consequently
  $|F_1|\le C\sqrt{\sigma(r)}\sqrt d/\sqrt{z-t}$.
* For $d\ge1$ and $z-1/4<t<z$, $U\asymp(r-E)(z-t)$ and $|N'|\le C(r-E)^2$. In the latter bound use $\sigma(E),\sigma(r)\le C(r-E)$. Thus $|F_1|\le C\sqrt{r-E}/\sqrt{z-t}$.
* In the preceding two estimates when $r\to0$, apply the same reasoning to $N-U^2$. The bounds on derivatives gain a factor tending to zero uniformly. To verify this, write $l=\lambda r,\ 0\le\lambda\le1$, and divide (6) by $r^2$. Then $E/r=\lambda/(1+\lambda)+O(r^2)$, $rw=1/(1+\lambda)+O(r^2)$, $A=1/(1+\lambda)+O(r^2)$, $B=\lambda/(1+\lambda)+O(\lambda r^2)$. The expansion of $A$ has error $O(\lambda r^2)$ too, as is seen by setting $\lambda=0$ in the rational expression. Therefore $\xi=1+O(r^2)$ uniformly, including the removable endpoint at $\lambda=0$. Since $\chi_y+\chi_z=-1+O(r^2)$, the limiting covariances are $\alpha=-E+O(r^3),\ \beta=1+O(r^2),\ \gamma=-1+O(r^2)$. For $z-1<t<z$ one has $X'=x+O(r^3),\ X''=x+O(r^3)$, also through the needed derivatives. The leading expression for $N$ is
$$
   (E-v)^2-(x-2v)^2+2U(x-2v)=U^2.
$$
  This gives the claimed improvement for the singular term. The contribution from $U^2$ itself is bounded by $C\sqrt r$.
* Suppose $d\ge1,\ y<t\le z-1/4$. Then $U\ge c(x-l)$ by the factorization, since $r-x\ge c r(1-x^2)$ and $\tau\ge1/(2r)$. For $x\le1/2$ the cancellation between the two square roots matters. Write
$$
  N-U^2 Q_0=v\,Q,\quad
  Q=2\alpha+4\sigma(x)-2X''(t)-(8+4\gamma)(x-E)
        +2(x-E)Q_0+v(\beta+4+4\gamma-Q_0).
$$
  The function $Q$ and its $x$-derivative vanish at $l$, and $|Q_{xx}|\le C/r$ on $[l,x]$ by $w\le1/r$. Hence $|F_0-F_1|\le C K+C v\sqrt U/r\le C K$, using $x-E\le r$ and $K=v/(\sqrt{x-E}+\sqrt U)$.
* For $x\ge1/2$ in the same region, $F_1$ is bounded by $C\sqrt e$. Indeed $v\le x-E\le e$, the derivatives $X',X''$ are $O(e)$, and $|N|\le Ce^2$. This suffices if $x-l\ge c e$. Otherwise $1-l\asymp e$, from $l-E=l^2(1-r^2)/(l+r)\le C(1-l)$. Take $c$ small so $1-x\asymp e$. On $[y,t]$ one then has $|\partial_t^2 N|\le Ce^2$, yielding $|N|\le C(x-l)^2$ by its double zero. This again suffices.

Finally $|F_0(t)-F_0(+\infty)|\le C(1-x)/\sqrt e$ by its polynomial formula, using the same bound if $x<E$. When the second square root vanishes the first line of (7) is immediate. These arguments give (7) with the indicated optional bounded term.

## 5. Resolvent and uniformity in the cutoffs

Let $\mu_{j,h}$ be the positive mixture obtained from $\mu_j$ by the random evolution through $T$. Write $D_h=D_{\mu_{j,h}}$ and $R_h(t)=\int F(t)\,d\mu_{j,h}$, suppressing $j$. Its cost increases at most by a factor $1+O(h)$, since $\log(1-X(u))$ has bounded derivative and (4) gives ${\bf E}\exp(C W)\le1+O(h)$. The resolvent identity reads
$$
 (1-h^2\partial_t^2)D_h=D_{\mu_j}-h^2 R_h. \tag{8}
$$
For rigor, apply Itô's formula with exponential discount to $K$ integrated against a smooth compactly supported test function of $t$. On the open two-root region this is a smooth function of parameters by factoring out the endpoint square roots and changing variables to fixed endpoints. Localize first to compact stopping sets. The limit at a meeting agrees with the isotropic layer by continuity. The integrated generator is bounded uniformly in the parameters for any fixed test function by (6), (7) and $\int_0^1 s^{-1/2}ds<\infty$. Indeed $F=0$ throughout the test support if $E$ exceeds its maximal $x$, and otherwise $1/\sqrt e$ is bounded in terms of the support. Hence localization and discount limits pass by dominated convergence. Apply the isotropic generator after meeting. This proves (8) distributionally.

Take limits along any $h\downarrow0,\ j\to\infty$. We claim
$$
 R_h^\infty=\int F_0(+\infty)\,d\mu_{j,h}=O(1),\qquad
 \sup_t\frac{|R_h(t)-R_h^\infty X(t)^5|}{P(t)}=o(h^{-1/2}). \tag{9}
$$
All pointwise estimates may first be read in essential supremum. Here are details controlling the terms at the right root.

For $t\le0$ the initial angular mass in $t\le z\le t+1$ is at most $C X(t)^{9/2}$ in $\mu_j$ units. Indeed $r-E=r^2(1-l^2)/(l+r)\ge\sigma(r)/2$, and at $x'=X(t+2)$ the layer is saturated and at least $c\sqrt{X(t)}$ in this range. Use $D_{\mu_j}(t+2)\le C X(t+2)^5$. For $t\ge0$ the mass of this unit interval in $m_j$ units is bounded by $C(1-X(t))$ by hypothesis, with constants enlarged on bounded intervals. Both weight functions vary at most exponentially under translations, and $e_T/e_0\le\exp(CW)$. For intervals crossing between the two regimes one can use $d\mu_j/dm_j\le(1-X(z))^{-1/2}\le C\exp(\max(z,0))$. Summing unit intervals and applying (4) therefore gives the same bounds after evolution. It also gives $m_{j,h}\{z\ge t\}\le C(1-X(t))$ for $t\ge0$, by summing the upper tail. These bounds handle the nonsingular right-root terms of (7), including the bounded term.

For the term with $J$, use (5) on each initial interval. For precision, displacements $W\ge a_0$ contribute $O(h^{-1/2}\exp(-c a_0/h))$ in the indicated local mass units for any fixed $0<a_0<1/4$. This follows by splitting $W$ into unit intervals beyond 1 and using (5) with the larger of $a_0$ and the displacement needed to reach $(t,t+1)$. The exponential factors dominate both the change of $e$ and the growth of the initial mass bounds. For $W<a_0$, an initial gap $d\le 3a_0$ gives the extra factor $C\sqrt{a_0}$. Initial $z$ outside $(t-2a_0,t+2a_0)$ contributes only $O(a_0^{-1/2})$ in local units. On the remaining interval, first exclude gaps $d<c_0$ at cost $C\sqrt{c_0+2a_0}\,h^{-1/2}$. For $x$ bounded below and $d\ge c_0$, the initial mass divided by local units goes uniformly to zero by (1) as $j\to\infty$ then $a_0\to0$. For $x$ near zero, $\omega(r_T)$ is uniformly small instead. Taking the lower cutoff on $x$ and $c_0$ to zero proves that the singular terms in (7) give $o(h^{-1/2})P(t)$. The argument only uses (1) for a fixed positive cutoff before taking the small-interval limit.

It remains to bound the $C D_h$ term in the first line of (7). The inverse in (8) on bounded functions is convolution with
$$
 G_h(s)=\exp(-|s|/h)/(2h).
$$
Convolution by $G_h$ is bounded uniformly in the weighted supremum norms with weights $X^5$ and $P$, as their logarithmic derivatives are bounded. For each fixed $j$ and small $h$, $\sup D_h/X^5$ is finite by compact initial parameters and (4) for $u$. From (7), the bounds just proved and (8) it is at most
$$
 C+C h^2\sup(D_h/X^5)+o(h^{3/2}).
$$
Absorption gives a uniform bound. This proves (9), including the subtraction at the center, since $|F_0(+\infty)|\le C\sqrt e$ and $1-X^5\le C(1-X)$.

Choose $j\to\infty$ with $\epsilon_j=o(h^{3/2})$. Add $B_j$ in (8), put $b_h=-h^2R_h^\infty$, and subtract $(1+b_h)X^5$. The right side then has weighted supremum $o(h^{3/2})$ with weight $P$ by (9) and the assumptions. Convolution with $G_h$ gives the same bound through two derivatives multiplied by $h^k$, since $h|G_h'|=G_h$ almost everywhere and $h^2 G_h''=G_h-\delta_0$. Thus $B_j+D_h-(1+b_h)X^5$ already satisfies the first error bound in (2), with weak derivatives. We next remove all residual singular measures.

## 6. From the resolvent to compact smooth layers

Fix $h,j$ as above. Constants may now depend on both. For a layer put $M_0=1+|u|+|y|+|z|$, leaving out missing roots. For every required fixed absolute $C_0$, taking $h$ small enough, (4) and compact initial parameters yield
$$
 \int \exp(4 C_0 M_0)\,d\mu_{j,h}<\infty .
$$
By the occupation bounds and Hölder's inequality, each of $u,y,z$ under the weighted measure $\exp(C_0 M_0)\mu_{j,h}$ has mass $O_{h,j}(|I|^{3/4})$ in an interval $I$ of length at most 1. In particular this statement for $y,z$ is only about surviving angular layers. No bound on their joint density is required.

Take a smooth radial probability density supported inside the unit disk in $\mathbb R^2$, and let $V$ have that law. Each unit projection has the same smooth even density $\varphi$. For an angular layer choose unit vectors $v_1,v_2$ with dot product $\xi$. Set $Y=v_1\cdot V,\ Z=v_2\cdot V$ and push the layer to
$$
 y'=y+\delta Y,\qquad z'=z+\delta Z .
$$
Use the symmetric formulas of Section 2 for $E',w'$, interchanging the new roots if necessary. Thus $u'=u+\delta U_0+O(\delta^2)$ with $U_0=(A v_1+B v_2)\cdot V$ a unit projection by construction. The remainder has the same bound through any fixed number of $V$-derivatives by Section 2. For an isotropic layer just shift $u$ by $\delta U_0$ with any unit projection $U_0$. Call the resulting mixture $\nu_\delta$, and write $\varphi_\delta(s)=\delta^{-1}\varphi(s/\delta)$.

We prove the estimate
$$
 \|D_{\nu_\delta}-\varphi_\delta*D_h-b_\delta X^5\|_\delta
       \le C_{h,j}\delta^{7/4},\qquad
 b_\delta=D_{\nu_\delta}(+\infty)-D_h(+\infty)=O_{h,j}(\delta^2). \tag{10}
$$
The last estimate follows by Taylor expansion in $u'-u$, whose expectation is $O(\delta^2)$.

Compare the averaged shifted layer with the original layer observed at $t-\delta V_0$, where $V_0$ is **any** unit projection of $V$. We can choose the projection separately for each radical and for each point of estimation. It is held fixed while computing derivatives there. Subtract the expected change of the central value times $X^5$ in the first radical. Let
$$
 s=\min(1,|t-u|,|t-y|,|t-z|)
$$
with absent roots omitted. For $k=0,1,2$, the absolute difference after $\delta^k\partial_t^k$, divided by $P(t)$, is at most
$$
 C\exp(C_0M_0)
 \begin{cases}
 \delta,& s\le 8\delta,\\
 \delta^2/s,&s>8\delta .
 \end{cases} \tag{11}
$$
We give the details, including the case of nearly coincident roots.

On $|t|\le M_0+3$ all reciprocal endpoint weights are bounded by $C\exp(CM_0)$. On this interval the first radical is a smooth factor times $\sqrt{(t-u)_+}$. The second radical is a smooth factor times
$$
 \sqrt{[(t-y)(z-t)]_+}.
$$
These smooth factors and their derivatives through any fixed order are bounded by $C\exp(CM_0)$ on the interval and its unit enlargement. Indeed use the factorization in Section 2 and the positive divided difference $(X(t)-X(q))/(t-q)=\int_0^1 X'(q+s(t-q))\,ds$, bounded below by $c\exp(-CM_0)$. This description is symmetric in the two roots even when they cross. For $t<-M_0-3$ both radicals vanish and only the central-value subtraction remains. For $t>M_0+3$ the angular radical vanishes. In the first radical subtract its central value using
$$
 \sqrt{x-E}-\sqrt{1-E}=\frac{-(1-x)}{\sqrt{x-E}+\sqrt{1-E}} .
$$
Derivatives in $u,t$ of this difference through any fixed order are $O(\exp(CM_0)(1-x))$. Taylor expansion and symmetry then give (11) at both tails, including the factor $1-X^5$ in the central subtraction at the upper tail.

Within the indicated interval consider first the initial radical. Choose $V_0=U_0$. At distance $s_0=|t-u|>8\delta$ from its edge, align the two square-root arguments using $u'-u=\delta U_0+O(\delta^2)$. Shifting by the $O(\delta^2)$ remainder costs $O(\delta^2/\sqrt{s_0})$ if $s_0\le1$, also after the scaled derivatives. The smooth amplitude difference has a mean-zero linear part of size $O(\delta)$ and a remainder of size $O(\delta^2)$. In the linear part subtract the unshifted radical, which again costs $O(\delta^2/\sqrt{s_0})$. Here and below the exponential factor is implicit. At $s_0\le8\delta$, change the coordinate $U_0$ of $V$ to $(u'-u)/\delta$, leaving the orthogonal coordinate fixed. The map is the identity plus $O(\delta)$ through three derivatives on a fixed neighborhood of the support. Its marginal density with the smooth amplitude included differs from the other integral's density by $O(\delta)$ through two derivatives in that coordinate and the necessary $t$-derivatives. This follows from the change of variables formula, using extension by zero off the smooth compact support. Move each scaled derivative of the radical onto this density by integration by parts. The radical on that support is $O(\sqrt\delta)$, giving $O(\delta^{3/2})$.

For the angular radical when $d\le32\delta$ and either integral is active, both factors have arguments $O(\delta)$. There exists a direction $v$ in the noise plane with $v_1\cdot v=v_2\cdot v=1$ and $|v|\le C$, since $1+\xi$ is bounded below for small $d$. For this last assertion use $1+\xi=(1-(A-B)^2)/(2AB)$, $A=B$ at the diagonal and the uniform derivative bounds. Move each scaled derivative on the radical onto the density and amplitude by integration by parts in this simultaneous translation direction. This proves an $O(\delta)$ bound through the scaled derivatives, sufficient even if $8\delta<s\le32\delta$ after an absolute change of constant.

In the remaining angular case the gap is $d>32\delta$. If the nearer edge is $y$, use $V_0=Y$. With $z$ nearer take $V_0=Z$. The nearer factor is now shifted identically in the two integrals. Denote its distance by $s_1$ and the farther distance by $s_2$. Outside the interval between the edges there is nothing to estimate unless $s_1\le\delta$. For $s_1\le8\delta$, the difference of amplitudes including the farther square root is $O(\delta/\sqrt{s_2})$, through scaled $t$-derivatives and ordinary noise derivatives up to order two. This follows by the mean value theorem since $s_2\ge24\delta$, with the exponential factor covering distances greater than 1. Move derivatives on the common nearer factor onto the noise density and amplitudes using the projection direction. The result is $O(\sqrt\delta\,\delta/\sqrt{s_2})=O(\delta)$. For $s_1>8\delta$, expand the amplitude with the farther radical to first order in the shifts. The remainder costs $O(\delta^2\sqrt{s_1}/s_2^{3/2})$. The linear term has zero mean against the unshifted nearer radical, so costs $O(\delta^2/\sqrt{s_1s_2})$. The same bounds apply to scaled derivatives since $\delta/s_i\le1/8$. Both bounds are $O(\delta^2/s_1)$. This completes (11).

Integrate (11) using the weighted interval bounds and dyadic distances from $8\delta$ to 1. The small-distance contribution is $O_{h,j}(\delta\cdot\delta^{3/4})$, and the rest is bounded by a constant times
$\delta^2[1+\sum_{2^k\delta\le1}(2^k\delta)^{-1/4}]$. This proves (10).

We can obtain compact smooth parameter densities with arbitrarily small further error at fixed $h,j,\delta$. First discard all but compact initial sets **in the measure $\mu_{j,h}$ before the last random shifts**. For angular layers take compact sets inside $y<z$. Isotropic layers have just one real coordinate. Both the weighted error after subtracting the central value and the cost of discarded layers tend to zero by dominated convergence. A dominating bound $C_\delta\exp(C_0 M_0)$ for the norm of each shifted averaged layer after central subtraction follows from (11) and the one-dimensional convolution bound for the reference layer. For each retained angular layer the distribution of $(y',z')$ is smooth with compact support because $|\xi|<1$. All fixed-order derivatives are bounded uniformly on the retained initial compact set. The same holds for $u'$ from isotropic layers. Thus their mixtures have smooth compact densities. Finally multiply the angular density by a smooth cutoff vanishing at $|y'-z'|<\kappa$, equal to one beyond $2\kappa$. The error of discarding this strip tends to zero in the same norm. For the first radical use coordinates $((y'+z')/2,y'-z')$ and change the first coordinate to $u'$. Its derivative $A+B$ is positive and uniformly bounded away from zero on the compact set. For the angular radical move $t$-derivatives off the two-root square root onto the smooth density and amplitude by integration by parts in simultaneous translation of $y',z'$. Neither operation differentiates the cutoff in the gap, and the strip has area $O(\kappa)$. The tail estimates in (11) apply as before. Away from that strip the change to $E',w'$ is smooth and nonsingular on each ordered half. This produces the required compact densities. Make all these further errors, including the central mass change, smaller than $\delta^2$ in the respective norms. The cost before discarding is at most $(1+O(\delta))$ times the resolvent cost by bounded shifts in $u$.

To finish, convolve $B_j+D_h-(1+b_h)X^5$ with $\varphi_\delta$ for the first term $R^{(h)}$ of (2). This preserves its bound for $\delta\le h$. The terms $B_j-\varphi_\delta*B_j$ and $\varphi_\delta*X^5-X^5$ have norm $\|\cdot\|_\delta=O(\delta^2)$ by symmetry, the bounds on second derivatives and local comparability of $P$. Take $S^{(\delta)}$ to include those terms and the centered errors from (10) and compact approximation, and absorb every remaining central change into $b$. Choosing $\delta$ sufficiently small gives (2). This proves the lemma.
