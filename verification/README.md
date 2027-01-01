# Checking the sector probabilities

Run the [check script](check.py) from the repository root. Use Python 3.11 through 3.13
with the pinned NumPy release, or an existing compatible NumPy installation. Keep Python
assertions enabled.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Independent calculation

The script builds the sum of the pairwise identity-minus-swap operators on explicit
subsets of down spins. It projects the actual product states onto numerical eigenspaces
and compares every resulting Gram row and spectrum to the polynomial formula. A deliberately
pooled minimum would miss the difference between calibrated and rotation-blind outcomes.
The large-ring test evaluates the degree-two polynomial by a separate Fourier transform.

## Expected output

```text
6 2 0.024025 0.0961
8 3 0.0320333 0.1602655
9 3 0.0592631 0.162409
scaled sector-two minimum 0 1.1250458
scaled sector-two minimum 128 0.738176
```

The first three rows give ring length, width, blind probability and calibrated probability
at contrast 0.31. The last two give offsets and scaled degree-two minima at 24,576 sites.
The limiting targets 1.125 and 0.75 require the analytic frequency argument. Finite
checks alone cannot control all spins or frequencies.

[Scientific overview](../science/README.md) · [Learning map](../learning/README.md)
· [Main page](../README.md)

## Which burst lengths protect an unambiguous locator?

From the project root run `python3 verification/check_rational_width.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/rational-width.md) explains the finite example and its limits.
