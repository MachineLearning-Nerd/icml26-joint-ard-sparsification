# Claim 1 — joint model and data sparsification

The initial toy campaign showed the intended mechanism: feature precisions
prune irrelevant model dimensions and per-sample noise variances down-weight
contaminated observations. That result remains available in
`outputs/c1_sparse_robust.csv` and `outputs/summary.json` as historical toy
evidence.

The current paper-scale evidence is the exactly-ten-route repair in
[Claim 1 — Paper-scale exactly 10](../claim-1-paper-scale-exactly-10/page.md).
It contains one synthetic route and nine tabular routes, 360 raw rows, nine
supporting routes, and one adverse Protein route. Protein is retained because
the joint model loses predictive RMSE there even though its sparsity and
outlier-recall signals remain present.

**Scoped verdict:** `VERIFIED_SCOPED_MIXED`. This is finite-budget evidence,
not a universal guarantee and not exact parity with unavailable author code.
