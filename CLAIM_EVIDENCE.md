# Claim-to-evidence map

This file records how a paper statement becomes a result in this repository.
Each line names the producer, the durable evidence, the verifier, and the
limitation that prevents overclaiming.

| Claim | Producer | Durable evidence | Verifier | Status |
|---|---|---|---|---|
| C1 — joint model/data sparsification | `repro/src/claim1_paper_scale.py` | `outputs/claim1_paper_scale/*.csv`, `validation.json`, `route07_sensitivity.json`, `CLAIM1_PAPER_SCALE_REPORT.md` | `repro/src/verify_claim1_paper_scale.py` and `repro/tests/test_claim1_outputs.py` | `VERIFIED_SCOPED_MIXED` |
| C2 — conjugacy and update families | `repro/src/verify_claim2_all_schemes.py` | deterministic stdout contract and `pages/claim-2-all-schemes/page.md` | `repro/src/audit_claim2_all_schemes_independent.py` | `VERIFIED_SCOPED_EXACT` |
| C3 — Table 3 reductions/ESS | `repro/src/claim3_table3.py` | expected output: `outputs/claim3_table3/results.json` | producer assessment plus contract in `.openresearch/artifacts/claim3_table3/` | `BLOCKED` until output is committed |
| C4 — Figure 3/Figure 4 | `repro/src/claim4_faithful.py` | expected output: `outputs/claim4_faithful/boston_rvm_raw.csv` and `results.json` | `repro/src/verify_claim4_faithful.py` | `BLOCKED` until output is committed |

## C1 production path

1. `claim1_paper_scale.py` loads the pinned synthetic/tabular routes and applies
   the declared split, target standardization, RFF, contamination, and seed
   protocol.
2. It compares joint heteroscedastic ARD with a homoscedastic model-only
   ablation and records raw rows rather than only aggregate claims.
3. `validation.json` records route metadata, aggregate values, and per-file
   SHA-256 digests.
4. `verify_claim1_paper_scale.py` recomputes row counts, route coverage, means,
   wins, hashes, the ten-route ledger, and the Protein sensitivity condition.
5. The result is nine supporting routes and one adverse route. The adverse
   route is part of the evidence, not an exclusion rule.

## C2 production path

1. `verify_claim2_all_schemes.py` computes the covariance-form and
   precision-form Gaussian posterior independently.
2. It checks determinant identities and scalar stationarity for EM and MacKay.
3. It solves the ℓ2 weighted-ridge and double-ℓ1 convex θ subproblems before
   checking their γ/λ map-back formulas.
4. It runs mutation gates against the equations and records the audited source
   URL and source digest.
5. `audit_claim2_all_schemes_independent.py` repeats the algebra with different
   cases, an independent solver path, KKT checks, and source-semantic mutations.

The phrase “closed form” is scoped correctly: hyperparameter/map-back updates
are closed form, while the double-ℓ1 θ subproblem is an iterative convex solve.

## C3 production path and blocker

`claim3_table3.py` is configured for Energy and Carbon with EM and Protein with
MacKay, using ten seeds and the paper's 10% contamination setting. Its
fail-closed assessment requires every reduction and sample-ESS target to lie in
paired-seed bootstrap intervals, all fits to converge, weight ESS to remain in
the declared range, and integrity checks to pass.

The producer is present, but `outputs/claim3_table3/results.json` is absent on
`main`. The paper does not publish all random-feature, bandwidth, split-seed,
or optimizer choices, and the linked author repository is pinned without the
claimed experiment implementation. Therefore this track is `BLOCKED`, not
silently marked as a reproduction.

## C4 production path and blocker

`claim4_faithful.py` uses the committed C1 synthetic grid for Figure 3 and
loads the real Boston route for the 20×7 Figure 4 design. It checks the full
RBF center basis, fixed contamination levels, equal-noise negative control,
Student-t and Huber comparisons, Huber stationarity, and the paper's
high-sparsity/low-contamination pattern.

`verify_claim4_faithful.py` is deliberately fail-closed and mutation-tested.
The output directory is not committed on `main`, so C4 remains `BLOCKED`.
`verify_joint_ard_robust_scale.py` is retained as historical synthetic proxy
evidence only; it must not be described as the real Boston Figure 4 result.
