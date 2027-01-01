# Which burst lengths protect an unambiguous locator?

**At exact rational filling below one half, odd reduced denominators alone give an extra limiting blind burst-detection probability over a diverging sublinear detuning.**

Use the [ring experiment](receiver.md) with unknown pure states, known burst length w and squared overlap 1−μ/w for fixed μ > 0. A wrong location is forbidden. Write ρ = a/b in lowest terms with 0 < ρ < 1/2, take n through multiples of 2b and compare w = ρn with w = ρn + h where h is integral, |h| grows without bound and h/n tends to zero.

Put τ = μ(1−ρ). In the detuned case the limit of w times optimal blind success is

> (μ/2) [1−exp(−μ(1−2ρ))].

At exact filling add zero for even b. For odd b add

> (μ/2) exp(−τ) [1−cos(π/b)] sinh(μρ).

Both calibrated limits are μ(1−exp(−μ))/2. Thus one quarter and two fifths differ qualitatively, even though both fill less than half the ring. The earlier [one-third calculation](resonance.md) gives the case b = 3.

## Why the denominator matters

For fixed spin deficit j the finite falling-factorial formula gives convergence of the polynomial Kⱼ(wx) with all fixed derivatives to f(x) = (1−βx)^j, β = 1/(1−ρ). The Gram identity and the same binomial domination as in the [sector argument](resonance.md) give a Poisson limit of mean τ. Indeed evaluating at integer separations approaching wx with 0 < x < 1/β gives the probability generating function at 1−βx equal to exp(−μx). The calibrated profile uses f(x) = exp(−μx).

For j ≥ 2 no fixed Fourier mode can minimize. The j = 1 limiting periodic profile is the centered, variance-normalized autocorrelation of an interval of length ρ on the unit circle. Its Fourier coefficients are positive exactly outside the multiples of b, since the nonconstant coefficients are proportional to sin²(πkρ)/k² and the mean vanishes. Every residue is a sum of two nonzero residues for b ≥ 3. Convolution gives strict positivity everywhere for every higher power and for the calibrated Poisson mixture. Riemann sums thus yield order n at each fixed mode. The sectors zero and one instead have an exact missing mode already at finite n.

For frequencies k with min(k,n−k) diverging, let ω = 2πk/n and let A(k) denote the unnormalized coefficient. The circular second difference gives

> w(2−2 cos ω) A(k) = −2f′(0) + 2f′(1) cos(wω) + o(1).

Only the kink at the origin and the two endpoints contribute at leading order. The smooth pieces have second differences of size and total variation O(w⁻²) by uniform derivative bounds. Summation by parts bounds their scaled contribution by O(1/(w|sin(ω/2)|)), tending to zero.

Write z = ρ/(1−ρ) < 1. For fixed j ≥ 2 the numerator is bounded away from zero. Odd j favors cosine one, even j favors cosine minus one because f′(1) = −βj(−z)^(j−1). At exact width the phases run through the b-th roots of unity. Each occurs within b steps of n/2 so the denominator can tend to four at any allowed cosine. The smallest cosine is −1 for even b and −cos(π/b) for odd b. For detuned lengths take k divisible by b near n/2. The residual phase advances by 2πbh/n, tending to zero in magnitude, and completes a turn in O(n/|h|) = o(n) steps. Both endpoints are attainable in the limit. Calibrated readout always favors cosine one.

The scaled minimum in a sector j ≥ 1 is therefore βj(1−z^(j−1)u)/2, where u = cos(π/b) only for an even deficit and exact odd denominator, and u = 1 otherwise. The adjacent-vector Rayleigh bound from the one-third proof still bounds the scaled minimum by a constant times j. Binomial domination permits averaging over deficits. The Poisson sum without the correction uses exp(τ(z−1)), and the even-deficit contribution uses exp(−τ)sinh(τz). This proves the formulas. Fixed nonzero offsets would couple the residue and frequency and are outside the comparison.

## A reproducible check

Compute the complete finite Fourier spectrum at spin deficit two for both fillings. The odd denominator prevents attaining cosine minus one. Run `python3 verification/check_rational_width.py` from the repository root with Python 3.10 or later and NumPy. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_rational_width.py)
