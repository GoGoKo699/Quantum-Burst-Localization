# Learning map

Eleven background milestones connect product states, symmetry and zero-error discrimination.
Nineteen further milestones build the receiver and explain the arithmetic dependence
of its asymptotic success.

The [textbook bridge](bridge.md) identifies the relevant sections of Watrous and works
through an example. Each entry names its earlier dependencies and the part of the proof
it helps explain.

## Background and preliminaries

### M01 · What makes a qubit state pure?

Identify a ray and explain why a common global phase has no operational meaning.

Prerequisites — None · [Textbook bridge](bridge.md)

### M02 · How can two states differ slightly?

Use squared overlap to separate a small change of direction from an arbitrary phase choice.

Prerequisites — M01 · [The exact receiver](../science/receiver.md)

### M03 · What determines a product overlap?

Multiply site overlaps and identify the sites where two candidate bursts disagree.

Prerequisites — M02 · [The exact receiver](../science/receiver.md)

### M04 · How does a detector abstain?

Include an extra outcome so the sum of all measurement effects remains the identity.

Prerequisites — M01 · [Textbook bridge](bridge.md)

### M05 · What is a forbidden outcome?

Translate zero probability into a kernel constraint using positivity of the effect.

Prerequisites — M04 · [The exact receiver](../science/receiver.md)

### M06 · How does a Gram matrix encode an experiment?

Relate its quadratic form to the norm of a linear combination of candidate vectors.

Prerequisites — M03 · [The exact receiver](../science/receiver.md)

### M07 · Why is a singular family restrictive?

Use a linear dependence to obstruct a positive common conclusive probability.

Prerequisites — M05, M06 · [The exact receiver](../science/receiver.md)

### M08 · Which labels are equivalent on a ring?

Show that cyclic shifts transport one start to any other without changing the overlap rule.

Prerequisites — M03 · [The exact receiver](../science/receiver.md)

### M09 · What does a common rotation preserve?

Identify the relative overlap as the invariant of two qubit rays and explain the role of Haar averaging.

Prerequisites — M02, M08 · [Textbook bridge](bridge.md)

### M10 · Why group equal sites into spins?

Use within-block symmetry to identify a maximal spin on each of the two parts.

Prerequisites — M03, M09 · [Textbook bridge](bridge.md)

### M11 · Which information survives averaging?

Connect total-spin sectors and multiplicity labels to the problem of locating an interval
with no orientation data.

Prerequisites — M05, M08, M09, M10 · [The exact receiver](../science/receiver.md)

## Narrative and innovation

### M12 · Why enlarge the set of candidate subsets?

Use all fixed-size subsets to calculate overlaps before restricting the actual decisions to translates.

Prerequisites — M08, M11 · [The exact receiver](../science/receiver.md)

### M13 · How does one exchange change the distance?

Count exchanges that increase and decrease the number of mismatched sites.

Prerequisites — M12 · [The exact receiver](../science/receiver.md)

### M14 · What connects exchange to total spin?

Express the sum of identity-minus-swap operators through the squared collective spin.

Prerequisites — M10, M13 · [The exact receiver](../science/receiver.md)

### M15 · Why does a polynomial describe a Gram row?

Use the distance recurrence and value at zero to identify each sector overlap uniquely.

Prerequisites — M06, M14 · [The exact receiver](../science/receiver.md)

### M16 · Where do the sector probabilities come from?

Expand the product overlap in this polynomial basis and recover the common spin weights.

Prerequisites — M03, M15 · [The exact receiver](../science/receiver.md)

### M17 · Can sectors share a successful flag?

Show why positivity imposes the no-error condition separately in each occupied sector.

Prerequisites — M05, M11, M16 · [The exact receiver](../science/receiver.md)

### M18 · How is the best flag constructed?

Factor the residual Gram matrix after subtracting the desired success multiple of the identity.

Prerequisites — M06, M07, M17 · [The exact receiver](../science/receiver.md)

### M19 · Which Fourier coefficient controls a sector?

Use circular symmetry to diagonalize its Gram matrix and find the least eigenvalue.

Prerequisites — M08, M18 · [The exact receiver](../science/receiver.md)

### M20 · What changes with calibration?

Compare taking a minimum after summing the sectors with summing their minima on six sites.

Prerequisites — M16, M19 · [Finite checks](../verification/README.md)

### M21 · Why scale the contrast inversely with width?

Hold the expected number of spins orthogonal to the background fixed as the burst grows.

Prerequisites — M02, M10 · [The one-third resonance](../science/resonance.md)

### M22 · How is the spin tail controlled?

Measure total excitation and spin together, then use a binomial upper bound on the deficit.

Prerequisites — M11, M21 · [The one-third resonance](../science/resonance.md)

### M23 · What is the limiting spin law?

Use polynomial convergence and the product overlap to determine the probability generating function.

Prerequisites — M15, M16, M22 · [The one-third resonance](../science/resonance.md)

### M24 · Why does the first deficit sector fail?

Read its missing constant mode from a centered interval autocorrelation.

Prerequisites — M19 · [The one-third resonance](../science/resonance.md)

### M25 · Why can higher sectors avoid this failure?

Convolve the positive frequency support of the centered profile to exclude any fixed-frequency zero.

Prerequisites — M19, M24 · [The one-third resonance](../science/resonance.md)

### M26 · How do the two edges enter a high frequency?

Apply a circular second difference and isolate the derivative jumps at the center and endpoints.

Prerequisites — M19, M25 · [The one-third resonance](../science/resonance.md)

### M27 · Which phases are available at one third?

Compare the two cosine values at exact width to the dense phase sweep at diverging offsets.

Prerequisites — M26 · [The one-third resonance](../science/resonance.md)

### M28 · Why are even deficits special?

Track the sign of the endpoint derivative to determine which extreme cosine minimizes a sector.

Prerequisites — M23, M27 · [The one-third resonance](../science/resonance.md)

### M29 · Can the minimum be averaged over spin?

Use an adjacent-site difference bound to pass from fixed deficits to the full distribution.

Prerequisites — M22, M23, M28 · [The one-third resonance](../science/resonance.md)

### M30 · What does the resonance reveal about calibration?

Connect the exact receiver to the limiting coefficient and distinguish the two allowed
width sequences from fixed offsets.

Prerequisites — M20, M29 · [The one-third resonance](../science/resonance.md)

[Proof route](../science/README.md) · [Main page](../README.md)

## Which burst lengths protect an unambiguous locator?

At filling 2/5, draw the fifth roots of unity. None sits at −1. At 1/4 the fourth roots include −1. Compare the smallest Fourier weight in these two cases before moving the burst boundary.

[Follow the argument](../science/rational-width.md) · [Check the example](../verification/check_rational_width.py)
