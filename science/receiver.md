# Locating a burst with no false answers

A ring of $`n`$ labelled qubits has background state $`|a\rangle`$ everywhere except
on one arc of $`w\lt n/2`$ sites, where each qubit is $`|b\rangle`$. The joint state
is a product. The receiver knows $`n,w`$ and $`p=1-|\langle a|b\rangle|^2`$ but neither
pure state. A joint measurement reports the first site or abstains. Reporting any wrong
site has probability zero for every pair and start. We maximize the minimum probability
of reporting the correct site. No training samples are given. The calibrated comparison
supplies both states.

## Finite optimum

Put $`d_t=\min(t,n-t,w)`$ for a cyclic offset $`0\le t\lt n`$. Define the polynomials for $`0\le j\le w`$

```math
K_j(d)=\sum_{\ell=0}^j(-1)^\ell
\binom{j}{\ell}
\frac{(n+1-j)_{\underline{\ell}}d_{\underline{\ell}}}
{w_{\underline{\ell}}(n-w)_{\underline{\ell}}},
```

where underlining denotes falling factorials. Define $`q_j`$ by expanding $`(1-p)^d=\sum_j q_j K_j(d)`$
on $`d=0,\ldots,w`$, with the zeroth power equal to one. These coefficients are probabilities.
For a real even sequence $`g`$ on the ring, write $`L(g)`$ for its smallest **unnormalized**
discrete Fourier coefficient. The optimal success probabilities are

```math
\begin{aligned}
P_{\rm blind}&=\sum_{j=0}^w q_j L\big((K_j(d_t))_t\big),\\
P_{\rm known}&=L\big(((1-p)^{d_t})_t\big).
\end{aligned}
```

Minimizing separately in each spin sector costs information. The [large-ring analysis](resonance.md)
quantifies the difference.

## Why the coefficients describe a measurement

For the proof, extend the family to every subset $`S`$ of size $`w`$. The product state
is symmetric within the two blocks. Coupling spins $`w/2`$ and $`(n-w)/2`$ gives one
copy each of total spin $`n/2-j`$, $`0\le j\le w`$. In Schur–Weyl coordinates the state
is therefore

```math
\sum_j \sqrt{q_j}\,|v_j(a,b)\rangle\otimes |u_{j,S}\rangle .
```

Fix phases by using permutations of a reference subset. Its stabilizer fixes the vector
in each multiplicity space. Those vectors span the irreducible permutation representation
of shape $`(n-j,j)`$. Their Gram entry for $`S,T`$ depends only on $`d=|S\setminus T|`$.

Here is one way to check its formula. On functions of subsets let $`D`$ sum the differences
between the value at a set and at all sets obtained by exchanging one inside and one
outside site. On the above representation its eigenvalue is $`j(n+1-j)`$. Indeed $`D`$
is the sum of $`I-\mathrm{SWAP}`$ over unordered pairs. Writing each swap as twice the
dot product of spin halves plus $`I/2`$ gives $`D=n(n+2)I/4-J^2`$, with $`J`$ the total
spin. On functions of $`d`$ its action is

```math
\begin{aligned}
(Df)(d)&=d^2[f(d)-f(d-1)]\\
&\quad +(w-d)(n-w-d)\\
&\qquad {}\times[f(d)-f(d+1)].
\end{aligned}
```

The displayed polynomial has value one at zero and this eigenvalue. To substitute
it, put $`F_\ell=d_{\underline{\ell}}`$ and use the identity for $`\ell\ge1`$,

```math
\begin{aligned}
D F_\ell &=\ell(n+1-\ell)F_\ell-c_\ell F_{\ell-1},\\
c_\ell &=\ell(w-\ell+1)(n-w-\ell+1).
\end{aligned}
```

The recurrence determines all values from zero. This proves the Gram
formula. The original product overlaps give the expansion defining $`q_j`$, unique because
the polynomial degrees are distinct.

Averaging any receiver over common rotations and cyclic shifts preserves the zero-error
constraint and can only increase the worst success. The rotation average leaves the
multiplicity vector intact while replacing the spin factor by the maximally mixed state
in each sector. The sectors can be read first. Each positive-weight sector inherits
the zero-error requirement by positivity. Cyclic averaging makes its conclusive probability
constant over starts.

For normalized vectors with Gram matrix $`G`$, a common conclusive probability $`z`$
requires $`G-zI`$ positive semidefinite. A measurement dilation separates orthogonal
successful flags from failure vectors with this residual Gram matrix. Conversely, factoring
the residual constructs such a dilation on the input span, extended arbitrarily on its
orthogonal complement. This works also for singular $`G`$, when only $`z=0`$ is possible.
The cyclic Gram matrices are circulant, giving the Fourier minima above. For calibrated
states one applies the same construction directly to the product vectors.

[Related work](../references/related-work.md) · [Check the formulas](../verification/check.py)
