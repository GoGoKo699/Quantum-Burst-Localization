# Finding an unknown burst on a quantum ring

**A detector may abstain but must never accuse the wrong site. How often can it locate
the first site of a burst without knowing either qubit state?**

The length of the burst can change the leading success probability even at the same
limiting fraction of the ring. A burst covering exactly one third of the sites is easier
to locate than one whose width differs from that value by a growing sublinear offset.
Giving the receiver both state directions removes this difference at leading order.

Let $`n`$ be a multiple of six and let $`w`$ be the known width. The background and
burst states are pure with squared overlap $`1-\mu/w`$. At fixed $`\mu=1`$, the limiting
values for the scaled success probability $`wP`$ are

| Width | Unknown directions | Both directions supplied |
|---|---:|---:|
| Exactly $`n/3`$ | 0.1853 | 0.3161 |
| $`n/3+h_n`$ with diverging sublinear offset | 0.1417 | 0.3161 |

The [full formula](science/resonance.md) holds for every fixed positive $`\mu`$.

## How the result works

A common rotation hides the physical directions while leaving a vector of position information
in each spin sector. The best conclusive probability in a sector is the smallest Fourier
coefficient of its overlap sequence. For a burst of exactly one third of the ring, the
frequency grid cannot attain the worst phase in even spin deficits. Moving the edge
by a diverging sublinear number of sites removes this protection.

## Which burst lengths protect an unambiguous locator?

At exact rational filling below one half, odd reduced denominators alone give an extra limiting blind burst-detection probability over a diverging sublinear detuning.

[Derivation](science/rational-width.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_rational_width.py)

## Reading routes

- [Scientific overview](science/README.md) and [principal result](science/receiver.md)
- [The one-third resonance](science/resonance.md)
- [Learning map](learning/README.md) and [worked example](learning/bridge.md)
- [Earlier work](references/README.md) and [bibliography](references/bibliography.md)
- [Question index](llms.txt)

## Reproduce the checks

Use Python 3.11 through 3.13 with the pinned NumPy release, or an existing compatible NumPy installation.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Direct spin projections test small rings. A second check distinguishes the two large-ring
frequency minima. See the [verification guide](verification/README.md) for the expected
results and scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
