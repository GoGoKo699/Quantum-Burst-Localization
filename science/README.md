# Finding an unknown burst on a quantum ring

An interval of anomalous qubits has two moving edges. A cyclic shift changes both edges
together. The first step is to separate state calibration from the position labels that
survive a common rotation. The second is to track how the discrete frequency grid resolves
the two edges.

## Proof route

1. [The exact receiver](receiver.md) — Separate spin sectors, compute their overlap
   sequences and build the conclusive measurement.
2. [The one-third resonance](resonance.md) — Locate the minimizing frequencies and control
   the spin tail at fixed total contrast.

## Scope

The input is one product train with two unknown pure states and a known overlap. The
detector may act jointly and must never give a wrong location. The width comparison
covers exact one third and diverging sublinear offsets. Fixed finite offsets and bounded-error
localization remain separate questions.

[Worked example](../learning/bridge.md) · [Earlier work](../references/README.md) ·
[Finite checks](../verification/README.md) · [Overview](../README.md)

## [Which burst lengths protect an unambiguous locator?](rational-width.md)

At exact rational filling below one half, odd reduced denominators alone give an extra limiting blind burst-detection probability over a diverging sublinear detuning.
