# Historical proxy — Boston-scale synthetic RVM robustness

This page preserves an earlier deterministic proxy run from
`repro/src/verify_joint_ard_robust_scale.py`. It used a smooth synthetic
one-dimensional signal with `n=506`, an RBF basis, 20 trials, and comparisons
with homoscedastic, Student-t, and Huber noise rules.

The proxy produced the following historical summary:

| Contamination | Homoscedastic | Joint ARD | Student-t | Huber |
|---:|---:|---:|---:|---:|
| 0% | 0.047 | 0.063 | 0.049 | 0.048 |
| 5% | 0.237 | 0.098 | 0.050 | 0.052 |
| 10% | 0.327 | 0.097 | 0.051 | 0.055 |
| 20% | 0.427 | 0.094 | 0.096 | 0.069 |
| 30% | 0.570 | 0.103 | 0.341 | 0.100 |

These values are **not** the paper's real Boston Figure 4 result. The paper
facing C4 producer is `repro/src/claim4_faithful.py`; it loads the real Boston
route and is paired with `repro/src/verify_claim4_faithful.py`. Its output
bundle is not committed on `main`, so C4 remains `BLOCKED`.
