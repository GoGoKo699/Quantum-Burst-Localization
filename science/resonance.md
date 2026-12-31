# A commensurate burst changes the leading success rate

Use [the ring experiment](receiver.md). Let $`n`$ run through multiples of six and fix
$`\mu\gt 0`$. Set $`p=\mu/w`$, taking $`n`$ large enough. Compare exact width $`w=n/3`$
with detuned widths $`w=n/3+h_n`$, where $`h_n`$ is integer, $`|h_n|\to\infty`$ and
$`h_n=o(n)`$. The two widths have the same limiting fraction and total signal strength.

In either case $`w P_{\rm known}\to\mu(1-e^{-\mu})/2`$. For unknown states,

```math
\begin{aligned}
\lim w P_{\rm blind}
&=\frac{\mu}{2}(1-e^{-\mu/3})+R,\\
R&=\frac{\mu}{4}e^{-2\mu/3}\sinh(\mu/3)
,\  w=n/3.
\end{aligned}
```

For detuned widths, $`R=0`$. At exact width, the extra term is strictly positive.
It comes from the even spin deficits. This comparison
concerns exact identification with permission to abstain. It does not address bounded-error
localization or a fixed finite offset from $`n/3`$.

## Sector weights

Put $`\beta=3/2`$. For each fixed $`j`$, the polynomial $`K_j(wx)`$ and its derivatives
converge uniformly on $`[0,1]`$ to $`f_j(x)=(1-\beta x)^j`$, by the finite formula.
The spin deficit is bounded stochastically by a binomial variable of parameters $`w,p`$.
In the basis with $`a`$ pointing up, one may read the total number of down spins together
with total spin. A deficit $`j`$ requires at least $`j`$ down spins. This gives tightness
and uniformly bounded second moments. Since $`|K_j(d)|\le1`$ at integer arguments, any
limit law $`q`$ has generating function

```math
\sum_j q_j(1-\beta x)^j=e^{-\mu x},\qquad 0\lt x\lt 1/\beta.
```

This follows by taking $`d=\lfloor wx\rfloor`$ in the Gram identity. Thus $`q`$ is Poisson
of mean $`\tau=\mu/\beta`$.

## Locating the lowest Fourier mode

For the calibrated sequence use $`f(x)=e^{-\mu x}`$, approached with all derivatives
by $`(1-\mu/w)^{wx}`$. In a fixed sector use $`f=f_j`$. Set $`\omega=2\pi k/n`$ and
let $`A(k)`$ be the Fourier coefficient of the sequence in question. Whenever $`\min(k,n-k)\to\infty`$,

```math
\begin{aligned}
&w(2-2\cos\omega) A(k)\\
&=-2f'(0)+2 f'(1)\cos(w\omega)+o(1).
\end{aligned}
```

To verify this, apply the circular second difference $`2g_t-g_{t-1}-g_{t+1}`$. At $`0`$
it equals $`-2f'(0)/w+o(1/w)`$ and at $`\pm w`$ it equals $`f'(1)/w+o(1/w)`$. Elsewhere
the nonzero pieces have maximum and total variation $`O(w^{-2})`$, using bounded second
and third derivatives of the approximants. Summation by parts bounds their scaled Fourier
contribution by $`O(1/(w|\sin(\omega/2)|))`$, which vanishes.

For $`j\ge2`$ the limiting Fourier coefficients at each fixed integer frequency are
strictly positive after division by $`n`$. Indeed the limiting periodic profile for
$`j=1`$ on the unit circle is the centered, variance-normalized autocorrelation of an
interval indicator of length $`1/3`$. Its Fourier support consists of the integers outside
$`3\mathbb Z`$, with positive coefficients there. Every integer is a sum of two elements
of that support, so all powers of degree at least two have positive coefficients everywhere
by convolution. The calibrated profile is the positive Poisson mixture of those powers,
including degree two. Riemann sums now rule out bounded frequencies as minimizers once
a high-frequency candidate of order $`1/w`$ exists. Sectors zero and one have zero minimum
already at finite $`n`$. The constant sequence misses all nonzero modes and the centered
indicator autocorrelation misses mode zero.

For $`j\ge2`$, $`f_j'(1)=-\beta j(-1/2)^{j-1}`$. The numerator above stays positive,
and the denominator is at most four. At exact width the available cosines are $`1,-1/2`$.
Each occurs for some $`k`$ within two of $`n/2`$. In the detuned case, along $`k`$ divisible
by three near $`n/2`$, the phase modulo $`2\pi`$ advances in steps $`6\pi h_n/n=o(1)`$
in magnitude. A full turn takes $`O(n/|h_n|)=o(n)`$ offsets. Either endpoint cosine
can be approached with denominator tending to four. We conclude

```math
\lim w L(K_j)=\frac{\beta j}{2}
\left(1-2^{1-j}c_j\right),
```

where $`c_j=1`$ unless $`j`$ is even and the width exact, when $`c_j=1/2`$. This formula
includes $`j=1`$. The calibrated derivative has negative sign at both ends, so both
width sequences select cosine one and give the stated calibrated result.

Finally, a difference of adjacent basis vectors bounds the least eigenvalue by $`1-K_j(1)=j(n+1-j)/(w(n-w))`$.
Hence $`wL(K_j)`$ is bounded by a constant times $`j`$ and the binomial domination permits
expectation limits. Averaging the formula against Poisson weights yields the two stated
constants. In particular the exact-width correction equals $`\beta\tau e^{-\tau}\sinh(\tau/2)/4`$.

[Finite receiver](receiver.md) · [Background and distinctions](../references/related-work.md)
