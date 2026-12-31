# Reproduce the finite calculation

A maximum-weight matching independently optimizes the equally weighted sign score over shell permutations. This upper bound agrees with the rank formula. The calculation tests small dimensions and a nonzero thermal tilt. It does not check convergence to a Gaussian or the distribution of implementation costs.

Use Python 3.11 or later with assertions enabled. Run from the root of this repository.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output, allowing for rounding in final digits

```text
Shell and threshold pairs 160
```

[Calculation](check.py) · [Assumptions and analytical proofs](../science/README.md)
