# A finite illustration and a better starting upper bound

The convergence proof does not require an efficient choice of trial functions. Here is a separate explicit improvement, using a positive sum of nine step families in the approach of [Soga, upper §1](https://github.com/gawakkyu0603-bit/physics/blob/831d8a31fd6963c839d781750dc0f62fffd068b6/OpenRSI-Physics/physics-commons-pc91555/upper.md). The search for coefficients used a floating-point linear program. All needed inequalities for the selected coefficients are checked over the entire energy range by rational enclosures in [verify.py](verify.py).

Set $c_5=3/(2\sqrt2\,{\rm B}(9/2,3/2))$. For a row $(a,u,b)$ put $\lambda=1/[2(1-a^2)]$. Use an angular component $c_5 b\,{\bf1}_{E-\lambda j>u}$, smoothing $u$ over a small interval to its right as explained below. The table gives integers $(100a,100u,10^6 b)$.

~~~text
72   6   26150
71  10    5528
69  14   19603
70  14     208
68  18   18582
66  22   19029
64  26   18890
61  30   18057
55  34   16296
~~~

Rescaling the tangential velocity multiplies the spatial density of the corresponding isotropic step by
$$
 (1+2\lambda r^2)^{-1}=
 \frac{1-a^2}{a^2}\left(\frac{1}{1-a^2x^2}-1\right).
$$
The isotropic inverse for this unit step vanishes for $E<u$ and above $u$ is
$$
 T_{a,u}(E)=\frac{1-a^2}{a^2}
 \left[\frac12\sum_{\pm}\frac{(1\pm au)^{3/2}}{(1\pm aE)^{5/2}}-1\right].
$$
For example expand the two simple fractions around $x=u$. The step density is proportional to $(x-u)_+^{3/2}$. Multiplication by $(x-u)^k$ and Abel inversion change a coefficient by ${\rm B}(1,3/2)/{\rm B}(k+1,3/2)=(5/2)_k/k!$. Summation gives the formula. Absolute convergence follows from $a<1$.

On $u\le E\le1$ this function increases with $E$ and decreases with $u$, directly by differentiation. For both comparisons use $(1-au)/(1+au)\ge(1-aE)/(1+aE)$. Its value at the threshold is nonnegative. On $E\ge0.06$ the program verifies
$$
 \sum_{u\le E} b T_{a,u}(E)<(9999/10000)E^{7/2}.
$$
The active set is fixed on each half-open initial cell between successive hundredths, the last including 1. Bound the sum at the right end using that active set, compare with the lower power at the left end, and bisect until successful. Every square root of a rational is bounded using integer square root on a grid of mesh $10^{-18}$. Below $0.06$ no term is present.

Now average each threshold over a smooth probability density supported in $(u,u+\eta)$ with $\eta$ sufficiently small. The same inequalities hold. Add the isotropic component $c_5$ times $E^{7/2}$ minus $c_5$ times the sum of the averaged weighted inverses. This is a positive smooth isotropic reserve at interior energies. The angular components are smooth and nonincreasing, and the spatial density is exactly Plummer. Their derivatives in $j$ are bounded for each fixed $\eta$, so differentiation at the center under the integral is valid. The budgets converge as $\eta\downarrow0$ to
$$
 S_{\rm nine}=\frac{2}{{\rm B}(9/2,3/2)}
       \sum \frac{b(1-u)^{3/2}}{1-a^2} > 4.37.
$$
The strict inequality uses ${\rm B}(9/2,3/2)=7\pi/256$ and $\pi<355/113$. The resulting feasible law has $S_*\ge S_{\rm nine}$ by taking the limit. In particular
$$
 \mathcal A \le L\sqrt{D_0/S_{\rm nine}} < L\sqrt{D_0/4.37}.
$$
The last expression is about $0.060849710$. This illustration alone does not certify convergence. The separate regularization and search arguments address that issue.
