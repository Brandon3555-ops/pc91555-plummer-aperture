# The sharp Plummer aperture coefficient by converging two-sided searches

## Result

For the Plummer potential and distribution class of [PC-91555](https://github.com/OpenRSI-Foundation/physics-commons/issues/15697), the answer is the following computable real. Write $m$ for the minimum of the compact measure problem in the next section. Then
$$
 \boxed{\displaystyle \mathcal A=L\sqrt{\frac{D_0}{15/2-3m/4}}},\qquad
 L=\frac{a\,{\rm B}(21/4,1/2){\rm B}(31/8,1/2)}{54\sqrt2},\quad
 D_0=\frac{8\sqrt2 a}{3(7/4)},\quad a=\frac{48\sqrt2}{5\pi}.
$$
Here $\mathrm B$ denotes Euler's beta function. The two finite searches below give a stopping procedure for **any** positive rational absolute tolerance. The answer uses the requested algorithmic alternative to a closed form. No convergence rate or computational efficiency is asserted.

The nontrivial equality is between the relaxed budget over measures and the supremum over smooth backgrounds with a positive isotropic reserve. Uniform approximation of the density alone does not suffice. Abel inversion costs one and a half derivatives. We match the variances at three moving square-root singularities, cancel the drift defect at the left turning point, then control the last singularity by the absence of concentrated right turning points. The final corrections preserve the exact spatial density and angular monotonicity.

**Proof map.** The [halo bounds](transfer.md) explain the use of earlier results of Zhang and Cui and of Soga. The [endpoint lemmas](endpoints.md) and [diffusion lemma](diffusion.md) prove the approximation estimates used below. Their notation is local to each appendix. In particular $h$ there denotes a smoothing scale, while in the distribution formula $h=8\pi^2 f$. The [nine-step example](example.md) separately improves the known upper endpoint. It is not a stopping test for the full procedure.

# Reduction to a regular background theorem

We first describe the measure problem and both finite searches. The regular background theorem that makes the searches converge is proved below. Write $h=8\pi^2 f$, $x=(1+r^2)^{-1/2}$, $g=x^2/(1-x^2)$, and set
$$
 U_x(c,p)=\sqrt{(1-(1-x)c)_+}-\sqrt{(1-(1-x)c-gp)_+}.
$$
A width $w$ means $j<2w$, and $c=1/(1-E), p=w/(1-E)$. An isotropic layer is allowed by setting $p=\infty$. Use the compact parameter square $1/c\in[0,1],\, p/(1+p)\in[0,1]$, with $U_x=0$ at $c=\infty$ for $0<x<1$. These are continuous kernels for fixed interior $x$. Define
$$
 m=\min_{\nu}\int c\,d\nu,\qquad
 \nu\ge0,\quad \int d\nu=1,\quad \int U_x\,d\nu=x^5\quad(0<x<1).
$$
For fixed $x$, at the infinite corner where both coordinates diverge we still set $U_x=0$. The variable $x$ is the potential, a decreasing bijection from strictly positive physical radii to $(0,1)$. All density constraints below are in these coordinates.

The objective is lower semicontinuous by monotone truncation. The isotropic Plummer law gives feasibility and finite objective. Compactness of probability laws on the square gives attainment. On taking $x\uparrow1$ the constraints already exclude mass at $p=0$ and $c=\infty$, by bounded convergence. No mass can have $E=0$ either, since any such mass at $p$ bounded below would contribute at least a positive constant times $x^{3/2}$ at small $x$.

For an ordinary model take the negative angular Stieltjes derivative at each $E$ (with width $j/2$), assigning any residual constant to the infinite-width layer. Denote the resulting measure including $dE$ by $\kappa$. Then $\nu=(2\sqrt2/3)\sqrt{1-E}\,\kappa$ is a feasible law. This follows by integrating over velocities or by the interval formula of [Soga, lower bound §1](https://github.com/gawakkyu0603-bit/physics/blob/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91555/lower.md). The function
$$
 B_h(x)=2\sqrt2\int_0^x\sqrt{x-E}\,h(E,0)\,dE
$$
has $B_h(1)=3$, and its left derivative at $1$ is $\tfrac32\int c\,d\nu$ by the Abel integral and boundedness of $h(E,0)$. The central budget is
$$
 S_h=\lim_{r\downarrow0}(B_h(x)-3x^5)/r^2
 =15/2-\tfrac34\int c\,d\nu,\qquad S_*=15/2-3m/4 .
$$
Thus $S_h\le S_*$. The geometric and probabilistic scaling argument of [Zhang and Cui](https://github.com/DelicateNorman/plummer-aperture-deficit/blob/f89c57ff9d7442dea938bf8424e23a7caa1ad141/lower.md) in the exact central-budget version of Soga gives a lower bound $L\sqrt{D_0/S_*}$.

A *regular background* will mean an exact density model of the form
$$
 h(E,j)=i(E)+\int_{j/2}^\infty k(E,w)\,dw,
$$
where $k\ge0$ is smooth on the closed half-plane $w\ge0$, supported in $[a,b]\times[0,W]$, $0<a<b<1$, $W<\infty$, and $i(E)\ge\gamma E^{7/2}$ for some $\gamma>0$ on $0<E\le1$. Here $i$ is determined by isotropic inversion. Such models have
$$
 S_h=\frac{4\sqrt2}{3}\int (1-E)^{3/2} k(E,0)\,dE.
$$
Indeed the derivative magnitude at $j=0$ is $k(E,0)/2$ and one can expand uniformly under the compact energy integral. In particular a nonzero finite budget occurs by taking a sufficiently small smooth layer positive on an interval at zero width and absorbing its density by a small change in the isotropic component.

**Regular background theorem.** For every feasible law of finite cost there are regular backgrounds with costs at most the law's cost plus an arbitrarily small positive number.

Given this theorem the supremum of regular budgets equals $S_*$. Below are precise searches which require no rate of regularization.

## Finite lower search

At stage $n$ use the first $n$ rational radii in the variable $x$ from a fixed dense enumeration, and replace the cost by $\min(c,n)$. On the compact parameter square these finitely many functions are uniformly computable. In fact the radicands may be cut off at $c=1/(1-x)$ and $p=1/g$ respectively and roots have modulus $\sqrt{|\Delta|}$. Subdivide the square into closed rational grid cells until every kernel and truncated cost is enclosed on every cell by rational endpoints of width at most $1/n$. This can be done using rational square-root enclosures. Over probability weights on these cells impose that lower and upper weighted sums bracket each of the specified target values. Minimize the sum of the lower cost endpoints times the weights by a finite rational linear program (enumeration of vertices suffices). Any feasible law, assigning boundary points by a fixed tie rule, gives feasible weights. The optimum is therefore at most $m$.

Conversely place optimizing weights on cell representatives and take a weak limit along a subsequence achieving the lower limit of the optima. This is feasible for every enumerated radius, and then all radii by continuity. Testing first any fixed truncation of $c$ shows by monotone convergence that its cost is no larger than that lower limit. Thus the lower estimates converge to $m$.

## Finite upper search

Dovetail over rational boxes with energy interval strictly interior and width interval $[0,W]$. On the box take nonnegative rational Bernstein coefficients in both variables, multiplied by a smooth cutoff. The cutoff is one on a smaller rational box reaching $w=0$, and vanishes to infinite order at both energy boundaries and the upper width boundary. One may use translated and rescaled copies of the transition $d(t)/(d(t)+d(1-t))$ with $d(t)=\exp(-1/t)$ for $t>0$ and zero otherwise. Extend the product by zero outside. These $k$ are effectively smooth. Their derivatives through any fixed order are computable including the edges by the exponential tail bounds. Every regular $k$ is approximable in $C^2$ by these functions on a slightly enlarged fixed box. Use the values of $k$ as Bernstein coefficients before rational approximation. Differentiating the Bernstein formula gives Bernstein averages of scaled finite differences, converging uniformly to the corresponding derivatives by their uniform continuity and the binomial variance bound. Take the coefficient precision fine enough for each degree and multiply by a fixed cutoff equal to one on the support.

Let $H(E,j)=\int_{j/2}^\infty k(E,w)\,dw$. Its density in units of $4\pi$ times spatial mass density is
$$
 F_H(x)=4\sqrt2\int_0^1\!\int_0^1
 q^2 H(x-q^2,2(x^{-2}-1)q^2(1-z^2))\,dz\,dq .
$$
This uses $x-E=q^2$ and $s=1-z^2$ in the velocity integral. It vanishes below $a$ and is computable through two derivatives on $[a,1]$, continuously in the indicated $C^2$ norm. Derivatives at the endpoint $x=1$ are one-sided. The unique isotropic correction is
$$
 i(E)=\frac{3E^{7/2}}{2\sqrt2\,{\rm B}(9/2,3/2)}
 -\frac{2\sqrt E}{\pi\sqrt2}\int_0^1 F_H''(E(1-z^2))\,dz .
$$
This is the Abel inverse by direct beta integration. The integral has no endpoint singularities. It vanishes below $a$, and has all the required smoothness for $E>0$. Accept a trial when certified interval subdivision proves $\inf_{[a,1]} i>0$. This semidecision succeeds for every strict trial by uniform continuity with effective moduli, using the displayed smooth compact formulas. Thus a sequence of accepted trials approaches the budget of every regular background. Their budgets are computable by the preceding integral at $w=0$.

Use rational outward enclosures on all constants. Convert the best lower cost bound and the largest certified positive budget to lower and upper bounds for the aperture coefficient using $L\sqrt{D_0/S}$. More explicitly, start with cost lower estimate $1$ and budget lower estimate zero. At round $n$, solve the $n$th finite program and raise the cost estimate if possible. Advance the first $n$ candidate tests, including budget enclosures, with increasing time and precision. Raise the budget estimate using only certified lower endpoints of successful trials. As soon as this is positive, evaluate both resulting coefficient bounds with outward rounding to accuracy $2^{-n}$. The beta constants are computable, for example from the defining integrals by rational power substitutions at both endpoints. The searches are interleaved, so an inconclusive positivity test cannot stall the enumeration. Stop when the gap is below the requested tolerance. Each successful background supplies its upper bound by a family of models fixed separately before taking the aperture limit.

# Proof of the regular background theorem

**Preparation.** Start from any exact feasible law $\nu$ of finite cost $m_\nu$. Apply the first probability construction in [the endpoint lemmas](endpoints.md), with progressively smaller energy cutoffs and slower logarithmic transition. Preserve the normalized widths during relocation. The estimates on the small-width marginal in the endpoint lemmas are applied to the *original* law. For the changed laws this marginal is the same near zero up to the normalizing scalar. Choose the small-width cutoff separately after each energy cutoff. It may be taken below the smallest possible saturated width among the remaining compact energies. The resulting normalized density differs from $x^5$ by $o(1)x^5(1-x)$, and the cost tends to $m_\nu$.

In the notation of [the diffusion lemma](diffusion.md), leave in $B_j$ the new narrow-width part and the low-energy isotropic addition including normalization. The narrow-width bound is in the endpoint lemmas. For the low-energy isotropic part the bound $|\partial_t^2 B|\le C x^5(1-x)$ follows near zero by substituting $E=xz$ in the integral against $E^{7/2}\sqrt{x-E}$. Both logarithmic derivatives of the energy taper are bounded uniformly. Near one use the fixed energy gap and $\partial_t=x(1-x^2)\partial_x$. This proves the required bound for their sum. All remaining layers have energies in a compact interior interval and widths bounded away from zero, for each fixed index. Replace saturated layers by isotropic ones and divide their probability weights and those of the other remaining layers by $\sqrt{1-E}$ to form $\mu_j$. Since $B_j$ is positive we have $D_{\mu_j}\le Cx^5$. The right-root condition follows from the right-turning-point lemma. The uniform integrability used there holds because the retained part is dominated by a bounded multiple of the original finite-cost measure and all moved mass is kept at energies below $1/2$. The separately treated low-energy isotope is at even lower energies.

**Smoothing.** Use the diffusion lemma at a scale $h\downarrow0$, choosing $j$ sufficiently large and the second scale $\delta$ sufficiently small in that order. Divide the positive mixture by its indicated central normalization $1+b$. Its cost has upper limit at most $m_\nu$. All finite widths now have a smooth compact density reaching at most the boundary $w=0$. The angular part of the distribution in the convention $h(E,j)=8\pi^2 f(E,j)$ has layer density $3/(2\sqrt2)$ times the density in the $\mu$ convention. The same conversion applies to isotropic mass.

**Two scales in the inversion.** The bounds on the central and isotropic repairs are stated for one scale to display the derivative loss. Here the total normalized residual is a sum of two pieces. Apply each linear estimate to the pieces separately at scales $h$ and $\delta$, respectively, dividing both estimates by $1+b$. The two small factors are $o(1)$ and $O_{h,j}(\delta^{1/4})$. The latter can be made arbitrarily small before decreasing $h$. Only the **sum** is used to define the corrections and prove their smoothness. In particular, near zero in the central Abel variable $q$, each piece of $H_E$ and its first two derivatives has bounds $O(q^{3/2})$, $O(q^{1/2})$, $O(q^{-1/2})$ at fixed scales. This suffices for the integrations by parts. Interior derivatives here may be taken weakly. The complete residual extends smoothly to $x=1$ since the final layer density is smooth and compact in energy, with the narrow replacement smooth up to zero width. For such densities the second radical near one has the smooth form obtained by substituting $w=q_E(x)z$ in its integral. This is why the smooth endpoint assertion in the central repair applies.

The central repair removes the error on a fixed neighborhood of one by adding a compact signed smooth angular density of size $o(1)$ and a signed isotropic density of size $o(1)$ on a fixed interior interval. We use its conclusion that the remaining residual is supported below some fixed $b<1$ and can be written as a smooth fixed cutoff times the total residual $R$ plus an error $o(1)$ in $C^2$ supported in a fixed compact interior interval. In particular it has the required regularity even though the constant controlling derivatives of order three and above can depend on the approximation.

**Isotropic repair of the remaining error.** Call the cutoff term $Q$. Its ordinary derivatives satisfy
$$
 |Q^{(j)}(x)|\le C\varepsilon_h h^{3/2-j} x^{5-j},\qquad 0\le j\le2 .
$$
For either scale (written $h$) the integral of $Q''(x)/\sqrt{E-x}$ from $(1-h)E$ to $E$ is bounded in absolute value by $2C\varepsilon_h E^{7/2}$. On the rest integrate once by parts. Both the boundary term at $(1-h)E$ and the integral of $Q'(x)(E-x)^{-3/2}/2$ are $O(\varepsilon_h E^{7/2})$, using $|Q'|\le C\varepsilon_h\sqrt{h}\,E^4$ and $Q'(0)=0$. The compact interior $C^2$ error contributes $o(1)E^{7/2}$ as well. Thus adding the isotropic inverse of **minus three times** the remaining residual changes $h(E,j)$ by at most $o(1)E^{7/2}$ uniformly. The factor three converts the normalized law to the physical density convention in the search. Abel inversion is exact by the beta integral. It preserves interior smoothness by splitting the integral near its upper endpoint and differentiating the smooth amplitude there. It is continuous at both endpoints. The small corrections change the cost by $o(1)$ since $E^{7/2}/\sqrt{1-E}$ is integrable and the other changes have fixed compact energy support.

**Positive reserve.** Fix a smooth compact box layer $k_{\rm res}$ strictly positive on the whole support of the signed angular repairs, including the required trace at zero width. Scale it down once so its isotropic completion is at least half the isotropic Plummer law. This is possible by the compact formulas of the upper search. The corrected laws are exact but may have small negative parts. Mix them with any fixed small positive proportion of this exact regular background. For all sufficiently late approximants the angular density is nonnegative everywhere and the isotropic component has a strictly positive multiple of $E^{7/2}$ in reserve. The changes of variables between angular-density conventions have bounded smooth factors with bounded inverses on the repair box. Taking the approximation limit first and then decreasing the mixing proportion proves the regular background theorem.

## Conclusion

For every admissible fixed model the first halo inequality gives the stated lower bound. Given any positive slack in the optimal central budget, the regular background theorem and strict approximation by the upper search give an exact smooth background within that slack. The second halo inequality supplies admissible fixed models with limiting aperture coefficients arbitrarily close to the associated upper bound. No model is varied inside a large-aperture limit. Letting the slack decrease to zero proves the boxed identity and hence termination of the two-sided procedure.
