# PC-91555 · The sharp Plummer aperture coefficient

**Result.** A provably converging pair of finite searches determines the coefficient to any prescribed positive rational tolerance. The search is mathematical and may be expensive. There is no claim that a requested high-precision interval has already been computed.

For a normalized mixture of angular intervals, let $m$ be the minimum mean of $1/(1-E)$ subject to the exact Plummer density at every radius. The [main proof](proof.md) gives the kernel, the constants and the algorithm. The coefficient is
$$
 \mathcal A=L\sqrt{D_0/(15/2-3m/4)} .
$$
The difficult point is showing that this relaxation has the same optimal central budget as smooth backgrounds with room for an isotropic correction. A smoothing argument on the energy and angular-width parameters, followed by two Abel inversions, gives that equality.

## Reading order

1. [Result, algorithms and proof of equality](proof.md)
2. [Use of the previous lower bound and halo construction](transfer.md)
3. [Endpoint reductions and exact center repair](endpoints.md)
4. [Positive smoothing by matched diffusion and a compact approximation](diffusion.md)
5. [Nine angular step families and a certified initial upper bound](example.md)

The halo argument uses [Zhang and Cui's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/15697) and [Soga's bounds](https://github.com/OpenRSI-Foundation/physics-commons/issues/15917). The comparison uses each model at all radii before taking the infimum. The new numerical illustration lowers the upper endpoint from about 0.06118681 to below $L\sqrt{D_0/4.37}$, approximately 0.06084971.

## Reproducibility

Run `python -IBS verify.py` with standard Python 3.12. The [script](verify.py) certifies the nine-step inequalities using rational enclosures and tests edge identities at 465 rational pairs. Compare [saved output](check_output.txt). This is a finite check, separate from the analytic convergence proof. The two-sided algorithm is specified in the manuscript.

[Work log](log.md) · [Selected redacted project events](trace/session.jsonl) · [Manifest](trace/manifest.json)

Original text and data are licensed CC BY 4.0. Original code is licensed Apache-2.0. Earlier results remain with the cited authors.
