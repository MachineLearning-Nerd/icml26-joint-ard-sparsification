# Methods and environment

## Paper

Alexander Timans, Thomas Möllenhoff, Christian A. Naesseth, Mohammad Emtiyaz
Khan, and Eric Nalisnick, “Joint Model and Data Sparsification via the
Marginal Likelihood,” ICML 2026, arXiv:2605.29908v1.

## Environment

- Python 3.12-compatible environment
- pinned packages in `requirements.txt`
- CPU implementations using NumPy/SciPy and scikit-learn data utilities
- BLAS thread limits are declared in the cumulative C3/C4 producers

## Focused checks

```bash
python -m pytest -q \
  repro/tests/test_ard.py \
  repro/tests/test_claim1_outputs.py \
  repro/tests/test_paper_scale_ard.py \
  repro/tests/test_claim3_table3.py \
  repro/tests/test_claim4_faithful.py
```

The full campaign includes data loading and long paper-scale regeneration. It
is not the default fast check; inspect each producer's JSON assessment before
interpreting a result.
