# From a discrimination measurement to a burst label

The educational source is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/),
Cambridge University Press, 2018. Section numbers and page numbers below follow the
author's [standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

## Where to start

- [§3.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (p. 132) supplies the ensemble
  measurement language used for the cyclic labels.
- [§7.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (p. 391) describes symmetric
  vectors, which appear separately on the two blocks.
- [§7.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (p. 408) gives the invariant
  probability measure for averaging over the hidden frame.

## From the textbook to the experiment

Replace a finite ensemble of arbitrary states by $`n`$ cyclic shifts of a single product
sequence. Add an abstention label to the measurement. Positivity forces a conclusive
flag for one start to annihilate all other starts. Rotational averaging removes the
orientation in each total-spin block while retaining the multiplicity vector that carries
the interval. The textbook supplies the measurement and symmetry language. The separate
minima and the restriction to a cyclic family are developed [here](../science/receiver.md).

## Worked example

Take $`n=6`$, $`w=2`$, squared overlap 0.69. The normalized overlap row at spin deficit
one is the centered interval autocorrelation, so its entries sum to zero. A zero eigenvalue
forces the common conclusive probability in this sector to vanish. In the calibrated
problem the other sectors can lift this zero before the minimization. The [direct calculation](../verification/check.py)
gives 0.024025 without calibration and 0.0961 with calibration. This is a finite example
of why changing the order of averaging and minimizing matters.

[Learning map](README.md) · [Full argument](../science/receiver.md) · [Earlier work](../references/README.md)
