# Compact energy reduction before smoothing

Use the variables of [Soga, lower.md §1](https://github.com/gawakkyu0603-bit/physics/blob/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91555/lower.md). Put $c(E)=1/(1-E)$, $p=w/(1-E)$, $w=t/2$ for an angular layer $0\le j<t$, and
$$
 g(x)=\frac{x^2}{1-x^2},\quad A_x(E)=1-(1-x)c(E),\quad
 U_x(E,p)=\sqrt{[A_x(E)]_+}-\sqrt{[A_x(E)-g(x)p]_+}.
$$
Here $0\le E<1,\ 0\le p\le\infty$, and the second term is zero at $p=\infty$. Write $F_\nu(x)=\int U_x\,d\nu$.

**Lemma.** Let $\nu$ be a probability with $\int c\,d\nu<\infty$ and $F_\nu(x)=x^5$ for $0<x<1$. There exist probabilities $\nu'$ approximating its $c$-moment arbitrarily well, for which
$$
      \sup_{0<x<1}\frac{|F_{\nu'}(x)-x^5|}{x^5(1-x)}
$$
is arbitrarily small and whose only mass outside some compact interior energy interval is a scalar multiple of the low-energy part of the isotropic Plummer measure. The multiplier tends to one. A variant makes it exactly one. Both modifications preserve the normalized angular widths of the removed original layers, so any further restriction needed on very small $p$ can be handled separately.

**Proof.** The isotropic probability $\sigma$ has $p=\infty$ and density
$$
         \frac{E^{7/2}\sqrt{1-E}}{\mathrm B(9/2,3/2)}\,dE.
$$
The beta integral gives $F_\sigma=x^5$. The original probability gives no mass to $p=0$, by dominated convergence as $x\uparrow1$. It gives no mass to $E=0$ either. On $E=0,\ p\ge b>0$, the kernel is bounded below by a positive multiple depending on $b$ of $x^{3/2}$ near zero. The equation $F_\nu=x^5$ excludes such mass, and one can take countably many $b\downarrow0$.

Take $0<\eta<1/8,\ L>1$. Use a smooth increasing cutoff $\rho(E)$ equal to zero below $\eta e^{-L}$, one above $\eta$, with Lipschitz constant $K/L$ in $\log E$, by translating and scaling a fixed smooth transition. Independently choose a smooth cutoff $\theta(E)\in[0,1]$, one below $1-\eta$ and zero above $1-\eta/2$. Write
$$
 \lambda=(1-\rho\theta)\nu,\quad M=\int c(E)\,d\lambda,\quad
 \zeta=(1-\rho)\sigma,\quad s=\zeta(\mathrm{all}).
$$
Then $M=o(1)$ and $s=O(\eta^{9/2})$ uniformly in $L$ by integrability and absence of an atom at escape. Let $\tau$ be a fixed smooth probability density supported in $(1/3,1/2)$. Move the deleted mass to this interior interval while preserving its **normalized angular width**:
$$
       \widetilde\lambda(dE',dp)=\tau(E')\,dE'\int_E\lambda(dE,dp).
$$
Define
$$
                   \nu'=\frac{\rho\theta\nu+\widetilde\lambda+\zeta}{1+s}.
$$
This is positive, normalized, isotropic below $\eta e^{-L}$, and its $c$-moment differs from that of $\nu$ by $O(M+s)$. The constants may depend on the original moment. Inaccessible large widths can be kept or capped above saturation on the compact energy interval.

For $x\le1/4,\ 0<q\le1,\ E\le qx/2$, at both $y=x$ and $y=qx$ one has $A_y(E)\asymp y$ and $g(y)\asymp y^2$. The identity
$$
  \sqrt{A}-\sqrt{[A-B]_+}
  \asymp \sqrt A \min(1,B/A)\qquad(A>0,\ B\ge0)
$$
therefore gives
$$
       U_x(E,p)\le K q^{-3/2}U_{qx}(E,p).
$$
Indeed $\min(1,xp)\le q^{-1}\min(1,qxp)$. Hence for $\gamma=\nu$ or $\sigma$,
$$
 \int_{E\le qx/2} U_x\,d\gamma\le Kq^{7/2}x^5,\qquad
 \int_{0<E\le x}\log(x/E)\,U_x\,d\gamma\le K'x^5.
$$
The second inequality follows by integrating the first over logarithmic scales, using $F_\gamma(x)=x^5$ for the portion $E>x/2$. Since the moved mass is invisible here and $\theta=1$ on $E\le x$, the error before normalization is
$$
      \int (\rho(E)-\rho(x)) U_x\, d(\nu-\sigma)=O(x^5/L).
$$
Normalization thus costs only a further $O(s x^5)$.

For $x\ge1/4$ away from one, the bound $0\le U_x\le1$ controls the error by $O(M+s)$. For $x=1-d$ and $0<d<1/128$, the unweighted change of the first square root in replacing $E$ by $E'$ is at most $d(c(E)+c(E'))$ since $1-\sqrt{[1-v]_+}\le v$ for $v\ge0$. Both second square roots vanish if $p>4d$. Otherwise their difference is at most $\sqrt{d(c(E)+c(E'))}$, using the global half-Hölder bound of the positive-part square root.

To estimate the affected mass put $y=1-16d$. For $c(E)\le1/(64d),\ p\le4d$,
$$
         A_y(E)-g(y)p\ \ge\ 1-1/4-\frac{4d}{16d}\ \ge\ \frac12 .
$$
Consequently
$$
 \nu\{p\le4d\}
   \le 64d\int c\,d\nu+\sqrt2\int\sqrt{[A_y(E)-g(y)p]_+}\,d\nu
   \le64d\int c\,d\nu+\sqrt2(1-y^5)\le Kd .
$$
Since $c(E')\le2$, applying Cauchy–Schwarz under $\lambda(dE,dp)\tau(E')\,dE'$ bounds the total effect of the move by
$$
          3Md+\sqrt{3d M}\sqrt{\nu\{p\le4d\}}
          \le K'(M+\sqrt M)\,d.
$$
The remaining numerator correction $F_\zeta(x)-s x^5$ is $O(sd)$ by the first-root estimate and $p=\infty$. This proves the uniform weighted error bound $O(L^{-1}+\sqrt M+s)$, which tends to zero as $\eta\downarrow0,\ L\uparrow\infty$.

# Endpoint lemmas for the layer relaxation

Write $g(x)=x^2/(1-x^2)$ and $e=1-E$. Here the kernel is unweighted, with the factor $\sqrt e$ moved from the probability into the kernel. Use
$$
 U(x;E,w)=\sqrt{(x-E)_+}-\sqrt{(x-E-wg(x))_+},\qquad
 F(x)=\int U\,d\mu=x^5 .
$$
Here $d\nu=\sqrt e\,d\mu$ is a probability, $p=w/e$, $m=\int d\nu/e<\infty$. A saturated layer $w=\infty$ means just the first square root. At $x=1$ the kernel is $\sqrt e$ for $w>0$. Mass at $p=0$ is excluded by taking $x\uparrow1$. There is no mass at $E=0$, since any positive portion there with $p$ bounded away from zero would contribute at least a constant times $x^{3/2}$ near zero.

## The marginal of narrow widths

Use $u=1-x$ and $t=1/g(x)=u(2-u)/(1-u)^2$. Then
$$
 B(u)=\int\sqrt{(1-u/e)_+}\,d\nu=1-\frac m2u+o(u),
 \qquad
 D(u)=\int\sqrt{[1-u/e-p/t]_+}\,d\nu=k u+o(u),
 \qquad k=5-\frac m2 .
$$
The first expansion is dominated convergence using $1/e$, and $D=B-(1-u)^5$. Write $N(s)=\nu\{p\le s\}$. Evaluating $D$ with $t=4s$, the integrand is at least $1/2$ on $e\ge2u$, $p\le s$, while $\nu\{e<2u\}=o(u)$. Hence $N(s)=O(s)$. Omitting $u/e$ inside the second radical changes the integral by at most
$$
 \sqrt{u N(t)\int_{p\le t}d\nu/e}=o(u).
$$
Consequently $\int\sqrt{(t-p)_+}\,d\nu=(k/2)t^{3/2}+o(t^{3/2})$. Integrating this against $(z-t)^{-1/2}$ on $(0,z)$ gives
$$
 \frac{\pi}{2}\int_0^z N(t)\,dt=\frac{3\pi k}{16}z^2+o(z^2).
$$
Taking upper and lower difference quotients on $[(1-\eta)z,z]$ and $[z,(1+\eta)z]$, then letting $\eta\downarrow0$, yields
$$
 N(s)=d s+o(s),\qquad d=3k/4. \tag{2}
$$
This includes $k=0$.

## Replacing narrow layers after energy cutoff

Suppose the energy cutoff has left nonsaturated layers at energies in $[\epsilon,1-\epsilon]$ for fixed $\epsilon>0$ and retained their original small-$p$ marginal $N$ (a common normalization near one merely rescales $N,d$). Fix a smooth decreasing cutoff $\chi$, one near zero and zero for arguments above one. Remove $\chi(p/\tau)$ of every nonsaturated layer, replacing the removed part in the $\nu$ convention by
$$
 d\,\phi(E)\chi(p/\tau)\,dE\,dp,
$$
where $\phi$ is a smooth probability density supported inside $(0.3,0.4)$. Normalize the result to the same total mass. Before normalization the mass change is $o(\tau)$ by (2) and integration by parts. The change in $m$ tends to zero since $\epsilon$ is fixed. The induced change of $F$ is $o(x^5(1-x))$ uniformly as $\tau\downarrow0$.

Indeed $B(u)-B(0)$ changes by $O(\tau u/\epsilon)$ and there is no change before normalization below the fixed energy cutoff. On a fixed interior interval the unnormalized change is $O(\tau)$. For $D$ near the centre omit $u/e$ inside the radicals on both the removed and replacing layers. This costs at most $C\sqrt{u/\epsilon}\min(t,\tau)$, using (2).
The remaining difference is bounded by
$$
 \sup_{0<s\le\min(t,\tau)}|N(s)-ds|=o(\min(t,\tau))
$$
using integration by parts against the decreasing test $\chi(p/\tau)\sqrt{(1-p/t)_+}$. The normalization contributes its vanishing relative change to $F(x)$ near escape and to $F(x)-F(1)$ near the centre, which have the requisite orders by hypothesis. This proves the assertion. Take $\tau$ separately sufficiently small for each energy cutoff.

The replacement is an ordinary smooth density of layers, constant in $p$ near zero. With $s=\log(x/\sqrt{1-x^2})$ its spatial density $F_{\rm rep}$ satisfies
$$
 |\partial_s^j F_{\rm rep}(x)|\le C_j x^5(1-x),\qquad j\ge 1,
$$
uniformly for small $\tau$. Indeed at $x$ near one the omitted radical integrated over $p$ equals
$$
 t A^{3/2}\int_0^1\sqrt{1-z}\,\chi(tAz/\tau)\,dz,\qquad A=1-u/e.
$$
All fixed numbers of $\partial_s$ derivatives give $O(t)$ since $A$ stays positive and the logarithmic derivatives of $\chi$ are bounded. The first radical has derivatives $O(u)$ there. Away from the centre $x-E-p(1-E)g(x)$ is affine in $E$ with derivative bounded away from zero for small $\tau$. Changing to that variable puts derivatives on a smooth compact amplitude, giving the interior bounds. The profile vanishes for $x\le0.3$ and is smooth up to $1$ by the formula above.

## Right turning points

For an active layer denote by $\ell<r$ its two turning points, the zeros of $x-E-wg(x)$. Ignore saturated layers. For the exact measure, no positive mass can have a prescribed right turning point $r_0\in(0,1)$. In fact the integral of $\sqrt{[x-E-wg(x)]_+}$ in $\mu$ equals the first-radical integral minus $x^5$.
Take the increment from $r_0$ to $r_0-\delta$ divided by $\sqrt\delta$. On the right side the limit is zero by dominated convergence. On the left the quotient is bounded below by $-1$ for every layer since $g$ is increasing. Its pointwise lower limit is nonnegative and is positive at every simple right zero $r_0$. Fatou's lemma applies since $\mu$ is finite, proving the claim.

For the remaining compact layers after both cutoffs, their $\nu_j$ measures satisfy
$$
 \sup_j\nu_j\{r\ge x\}\le C(1-x),\qquad
 \lim_{\eta\downarrow0}\limsup_{j\to\infty}\sup_{x\ge c}
 \frac{\nu_j\{|s(r)-s(x)|\le\eta\}}{1-x}=0
 \quad(0<c<1).
$$
The first bound is used for $x\ge 1/2$. Here the energy relocations retain the $p$ marginal up to bounded scalar factors, their total moved mass tends to zero, and $1/e$ is uniformly integrable in $\nu_j$. The first assertion follows from $p=t(r)(1-(1-r)/e)\le t(r)$ and $N(z)=O(z)$. On compact intervals of $x$ the second follows from absence of right atoms for the exact measure and vanishing total variation of the alterations. For $x\uparrow1$ put $u=1-x$. Within that window $1-r=u(1+O(\eta))$ by the bounded logarithmic derivative in $s$. Layers with $e<M u$ have mass $o(u)$ uniformly for fixed $M$ by uniform integrability. All remaining layers have
$$
 p\in 2u\,[1-O(\eta+u+1/M),1+O(\eta+u+1/M)].
$$
By (2) their mass is at most $C u(\eta+u+1/M)+o(u)$. Sending $M$ to infinity proves the claim. This also covers a restriction to layers with $s(r)-s(\ell)\ge c$.

## Central repair after smoothing

Keep $g(x)$ and the unweighted measure $\mu$ as above. Suppose a smooth approximation has normalized density $x^5+R(x)$, with $R$ smooth up to $x=1$ and
$$
 |\partial_s^j R(x)|\le\epsilon_h h^{3/2-j}x^5(1-x)
 \quad(0\le j\le2),\qquad \epsilon_h\to0,\quad h\downarrow0.
 \tag{3}
$$
Only the central collar needs these bounds for this step. We construct a signed smooth change of layer density of size $O(\epsilon_h)$, supported at fixed interior energies and bounded widths including width zero, plus a signed isotropic change of the same size at the same energies. Their net density is
$$
 -\psi(x)R(x)+L(x),\qquad
 \|L\|_{C^j([0,1])}\le C_j\epsilon_h h^{3/2}\quad(j\ge0),
 \tag{4}
$$
where $\psi$ is a fixed smooth cutoff equal to one near $1$ and $L$ has fixed compact support in $(0,1)$. Thus a fixed small positive reserve in the layer and isotropic densities suffices. The residual after this step vanishes near $1$.

Choose a smooth probability density $\varphi$ compactly supported inside $(0.3,0.4)$. For each such energy put
$$
 b(x)=1/g(x),\qquad q_E(x)=(x-E)b(x).
$$
On $[E,1]$ this has simple zeros at $E$ and $1$, and is positive between them. The derivatives at the two zeros are $b(E)>0$ and $-2(1-E)<0$, uniformly separated from zero. Fix $a>0$ small enough that $q_E(x)\in[0,4a]$ on this interval occurs only in two disjoint endpoint collars with derivatives separated from zero. Denote the right inverse on $[0,4a]$ by $X_E$. Take $\psi$ supported so close to $1$ that $q_E(x)\le a$ on its support for all such $E$.

Define on $q\ge0$, extending by zero beyond the right collar,
$$
 H_E(q)=\sqrt{b(X_E(q))}\,\psi(X_E(q))R(X_E(q)),
 \qquad
 k_E(w)=\frac2\pi\int_0^w\frac{H_E''(q)}{\sqrt{w-q}}\,dq .
$$
The support of $H_E$ lies in $[0,a]$. Since $R(1)=0$, $H_E(q)$ equals $q^{3/2}$ times a smooth function up to zero, jointly smooth in the energy parameter. Thus $k_E$ is smooth also at $w=0$, as follows by setting $q=wz$ in the integral and absorbing $q^{-1/2}$ into the beta weight. Abel inversion gives
$$
 \int_0^q\sqrt{q-w}\,k_E(w)\,dw=H_E(q)
$$
by the beta integral and $H_E(0)=H_E'(0)=0$.

The identity $\partial_s=x(1-x^2)\partial_x$ and $q\asymp1-X_E(q)$ give
$$
 |H_E^{(j)}(q)|\le C\epsilon_h h^{3/2-j} q^{3/2-j}\qquad (j=0,1,2).
$$
At $w>0$, split the Abel integral at $q=(1-h)w$ with $0<h<1/2$. The short piece is bounded by
$C\epsilon_h h^{-1/2}w^{-1/2}\sqrt{hw}=C\epsilon_h$.
On the long piece integrate by parts once. The endpoint term is at most
$C\epsilon_h h^{1/2}\sqrt w/\sqrt{hw}$ and the integral has the same bound by integrating $(w-q)^{-3/2}$. Hence $\sup|k_E|\le C\epsilon_h$. For $w\ge2a$ integrate by parts twice instead. The support of $H_E$ is then separated from $w$, so mixed derivatives of $k_E$ of all fixed orders are $O(\epsilon_h h^{3/2})$ on bounded $w$ ranges.
Indeed in the twice-integrated formula change $q$ back to $y=X_E(q)$, giving
$$
 k_E(w)=\frac{3}{2\pi}
 \int_{\operatorname{supp}\psi}
 \frac{\sqrt{b(y)}\,\psi(y)R(y)\,[-q_E'(y)]}{(w-q_E(y))^{5/2}}\,dy ,
 \qquad w\ge2a.
$$
No energy derivative hits $R$ in this formula.

Let $\zeta(w)$ be one up to $2a$, zero from $3a$ on, and smooth. Add the signed density
$$
 \varphi(E)\zeta(w)k_E(w)\,dE\,dw
$$
in $\mu$ and subtract its $w$ integral at each $E$ as saturated isotropic mass. The first square roots cancel exactly, as do the changes of total $\nu$ mass and $m$. The net density change is
$$
 -\sqrt{g(x)}\int \varphi(E)
 \left[H_E(q_E(x))+T_E(q_E(x))\right]dE ,
$$
with both terms zero for negative arguments and
$$
 T_E(q)=\int_0^q\sqrt{q-w}\,(\zeta(w)-1)k_E(w)\,dw .
$$
The tail $T_E$ is supported in $q\ge2a$ and all its fixed mixed derivatives are $O(\epsilon_h h^{3/2})$ on bounded $q$ ranges, by the preceding bound and a change of variable $v=q-w$ putting derivatives on the amplitude extended by zero. In this expression positive $q_E(x)$ requires $x>E>0.3$, so $q$ is bounded. The resulting tail term in $x$ is supported away from both endpoints.

The term with $H_E$ on the right branch gives exactly $-\psi R$. On the left it is confined to $x$ in a fixed compact interval about $[0.3,0.4]$. For fixed such $x$ change variables from $E$ to $y=X_E(q_E(x))$ using
$$
 E=E(x,y)=\frac{x b(x)-y b(y)}{b(x)-b(y)} .
$$
This is smooth with $\partial_yE>0$ uniformly near $y=1$ since at $1$ the derivative is $2(1-x)/b(x)>0$. Shrink the chosen collar if needed. Thus the left contribution is
$$
 -\sqrt{g(x)}\int_{\operatorname{supp}\psi}
 \varphi(E(x,y))\,\partial_yE(x,y)\sqrt{b(y)}\,\psi(y)R(y)\,dy .
$$
Here $\varphi$ is extended by zero, so the domain in $y$ is fixed. Differentiation in $x$ now leaves $R$ untouched, giving all the bounds in (4).

An ordinary reserve for these signed changes can be fixed in advance. Choose a nonnegative smooth density of layers in $\mu$, compact in the interior energy interval and in $w\ge0$, positive on $\operatorname{supp}\varphi\times[0,3a]$. Its spatial density vanishes near zero and is smooth up to $1$. Indeed its second radical can be integrated in the variable $q_E(x)-w$ near $1$, factoring out $\sqrt{g(x)}q_E(x)^{3/2}=(x-E)^{3/2}/g(x)$ there. On interior $x$ intervals one can first change energy to $x-E-wg(x)$ for the second radical and to $x-E$ for the first. The isotropic inverse of this spatial density is bounded and vanishes near zero. Add a sufficiently small positive multiple of the layers to the isotropic Plummer model and subtract the same multiple of their isotropic inverse. This gives an exact model with the required strictly positive layer and isotropic reserves. Mixing in a fixed small fraction of it before the signed change costs an arbitrarily small moment change and rescales the residual by a fixed factor.
