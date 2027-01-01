# From central budget to aperture coefficient

We use two published arguments with fixed versions. The original halo scaling is due to [Xinglang Zhang and Zhiqing Cui](https://github.com/DelicateNorman/plummer-aperture-deficit/tree/f89c57ff9d7442dea938bf8424e23a7caa1ad141). The exact budget lower bound and the slope-transfer construction are due to [Yohtaro Soga](https://github.com/gawakkyu0603-bit/physics/tree/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91555). This section specifies the inputs used from them and why the latter construction applies to **every** regular background. It does not require uniform estimates over backgrounds.

Put
$$
 \alpha=7/4,\quad a=48\sqrt2/(5\pi),\quad
 D_0=8\sqrt2 a/(3\alpha),\qquad
 L=\frac{a}{54\sqrt2}{\rm B}(21/4,1/2){\rm B}(31/8,1/2).
$$
Here $a$ is a scaling constant, unrelated to endpoints of energy intervals.

## Necessary bound

For a fixed model of finite limsup, [Soga, lower §§1 and 3](https://github.com/gawakkyu0603-bit/physics/blob/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91555/lower.md) gives a probability law $P$ on positive width factors $C$ such that
$$
 S_h\ge D_0\int C^{-2}\,dP,\qquad
 \limsup R^{23/4}\Delta_f(R)\ge L\int C\,dP.
$$
The hypotheses are precisely positivity, angular monotonicity, the shell identity, boundedness of $h(E,0)$ and finiteness of this limsup. Here one truncates each layer at circular angular momentum for the halo rescaling. This changes neither the model on accessible orbits nor its central cost.

To recall the normalization, take the interval mixture of the phase measure $h\,dE\,dj$ and weight each layer by its full accessible interval length. Rescale energy by $R$, interval length by $R^\alpha$, and mass by $R^{2\alpha}$. Logarithmic averaging over $R$ gives the homogeneous limit with energy marginal $a e^{5/2}de$ and length $Ce^\alpha$. Uniform mixing over an interval gives mean angular coordinate $Ce^\alpha/2$. The marginal follows by Abel inversion of the limit density $3y^3$ against the kernel $1/\sqrt{2(y-e)}$, with $y=R/r$. Passage through this kernel uses integration over a compact $y$ interval and the aperture moment for the angular tail as in the cited proof. Inserting the resulting limit into the central loss at $r^2=R^{-\alpha}$ gives the first inequality. Inserting it into the aperture moment gives the second. Jensen's inequality now gives $L\sqrt{D_0/S_h}$. In particular no assumed pointwise asymptotic expansion of a candidate minimizer is needed.

## Sufficient bound from an arbitrary regular background

Fix $H(E,j)=i_0(E)+H_a(E,j)$ regular with budget $S>0$. Write $\ell(E)=-\partial_jH_a(E,0)$. It is smooth, nonnegative and compactly supported away from both endpoints, and $S=(8\sqrt2/3)\int(1-E)^{3/2}\ell(E)\,dE$. Fix $C>\sqrt{D_0/S}$.

In [Soga, upper §§2–5](https://github.com/gawakkyu0603-bit/physics/blob/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91555/upper.md) take the smooth shape $P$ to be a probability mixture of uniform densities on intervals $[0,s]$ with smooth mixing density supported just below $s=1$. Thus $P$ is constant near zero and nonincreasing. As the mixing support approaches one, its mean $\mu$ tends to $1/2$ and $D=\alpha^{-1}\int -P'(v)/v\,dv$ tends to $1/\alpha$. Take the support close enough that
$$
 aD/C^2<\int(1-E)^{3/2}\ell(E)\,dE .
$$
Choose smooth $l\ge0$ of compact support inside $\{\ell>0\}$ with strict margin $l<\ell$ there and weighted integral $aD/C^2$, using a compact cutoff then scaling. The entire change to the original construction is to use this $\ell,l$ and the present $H_a,i_0$.

More explicitly put $\delta=C\epsilon^\alpha$ and use the two added components of that construction,
$$
 H_w=\frac{a}{C} E^{\alpha-1}(1-\tfrac{80}{63}E^2+\beta E^{11/4})
       \chi(E/\epsilon)P(j/(CE^\alpha)),\qquad
 H_c=-\frac{\delta}{D}(1-E)l(E)
       W\big(j/(\delta(1-E))\big).
$$
Here $\chi$ averages $(1-(u/s)^{7/2})_+^3$ over a smooth probability density in $1<s<2$, $W(v)=\int u^{\alpha-1}\chi(u)P(v/u^\alpha)\,du$, and
$$
 \beta=\frac{C(5/2+\alpha)\mu\,{\rm B}(5/2+\alpha,1/2)}
              {2\,{\rm B}(5/2+11/4+1,1/2)}.
$$
Subtract from $i_0$ the isotropic inverse of the physical density of $H_w+H_c$. All these expressions concern positive binding energy and are set to zero for $E\le0$. The following checks spell out why the cited estimates can be used here.

* The derivative $\partial_j H_c$ is between zero and $l(E)$ because $-D\le W'\le0$. Its support is at $j=O(\delta)$ on a fixed compact interval with a strict margin in the background slope. Uniform continuity makes $H_a+H_c$ angularly nonincreasing for small $\epsilon$. Both terms vanish at large $j$, hence their sum is nonnegative. The added weak component $H_w$ is separately nonnegative and nonincreasing.
* Choose $x_0<1/4$ below the support of **all** finite-width background layers and $l$. Here $i_0$ is exactly the isotropic Plummer law. The low-energy calculation of upper §3 applies unchanged. The remainder $G$ of $3x^5$ after the weak component has $G''\ge0$ there for sufficiently small $\epsilon$, and $G=O(x^{5+7/2})$ as $x\to0$ for fixed $\epsilon$. The two correction powers in $H_w$ cancel respectively the radial factor and the first angular loss. Positivity follows from the cutoff loss with exponent $7/2$, smaller than both $11/4+2$ and $2(11/4)$.
* For $E\ge x_0$, upper §4 estimates only the **added** density. Its inverse tends uniformly to zero. The cancellation needed near $x=1$ uses exactly the weighted integral prescribed for $l$. The bound there is $O(\sqrt\delta+\epsilon/\sqrt\delta)=o(1)$ since $\alpha<2$. The possible singularity in the second derivative has exponent $3/7<1/2$, integrable even against the endpoint Abel kernel. The proof on the other compact intervals uses only smoothness and compact support of $l$ and the shrinking support of $H_w$ in energy. Thus the present strictly positive isotropic reserve on $[x_0,1]$ suffices. Abel inversion gives the exact density, continuity at both endpoints and interior smoothness as in the cited estimates.

For each resulting fixed model the weak component has leading tangential shell moment
$$
 \frac{a C\mu}{\sqrt2}{\rm B}(21/4,1/2)x^{27/4}.
$$
The remaining low-energy isotropic part contributes $O(x^{4+7/2})$ and hence a strictly smaller order. Integration against the cap kernel, using $\tfrac12\int_0^1 y^{23/4}\arccos y\,dy={\rm B}(31/8,1/2)/27$, gives the coefficient $2LC\mu$. Taking the infimum over these fixed models permits first $\mu\to1/2$ and then $C\downarrow\sqrt{D_0/S}$. This proves the required sufficient bound.
