# Paper-to-code evidence map

This document maps the paper's central model and experiment sections to the
repository's implementation. “Verified” means the local scoped check passed;
it does not mean that every paper result has been reproduced.

## Model and conjugacy

The paper models feature precisions `γ` and per-sample noise variances `λ` in a
Gaussian sparse Bayesian regression. The implementation in `repro/src/ard.py`
and `repro/src/verify_claim2_all_schemes.py` checks the equivalent covariance
and precision representations:

- data-space covariance: `C = X Γ⁻¹ Xᵀ + Λ`
- posterior precision: `Σ⁻¹ = Γ + Xᵀ Λ⁻¹ X`
- posterior mean: `μ = Σ Xᵀ Λ⁻¹ y`

The code names and update conventions are documented in the source; the
important audit invariant is that the same variance/precision convention is
used consistently in the likelihood, posterior, and updates.

## Section 3 and Appendix B — C2

| Paper scope | Repository evidence |
|---|---|
| Sections 3.1–3.2 | `repro/src/verify_claim2_all_schemes.py` |
| Equations 3–7 and 10 | covariance, posterior, EM, and MacKay checks |
| Appendix B.2–B.7 / equations 17–70 | ℓ2-IRLS and ℓ1-IRLS surrogate/map-back checks |
| ℓ1 qualification | iterative convex θ solve plus closed-form γ/λ map-back |

The primary audit covers six deterministic cases. The independent audit covers
seven different cases, source-semantic mutations, numeric mutations, and an
independent double-ℓ1 KKT/epigraph path. The source is pinned by the hash in
[SOURCE_MANIFEST.md](../SOURCE_MANIFEST.md).

## Sections 5.1–5.2 and Appendix D.2 — C1

`repro/src/claim1_paper_scale.py` follows the paper-scale reproduction envelope:

- synthetic sparse-signal grid at `n=500`, `d=50`, and `ntest=1000`
- nine named tabular routes: Boston, Yacht, Concrete, Energy, Carbon, Protein,
  Power, Kin8nm, and Elevators
- 20% uncontaminated test split
- standardized targets and 256 random Fourier features
- clean and 10% response-contamination conditions
- ten seeds per route and a 2,000-row training cap where required

The exact ten-route report is in `CLAIM1_PAPER_SCALE_REPORT.md`. Route 7
Protein is adverse for predictive RMSE and remains in the committed artifact.

## Table 3 / Appendix D.1–D.2 — C3

`repro/src/claim3_table3.py` targets the paper's Energy, Carbon, and Protein
Table-3 entries with the declared EM/MacKay choices, damping, warm-up,
clipping, update cadence, convergence rule, and bootstrap comparison. The
producer writes `results.json` and reports `VERIFIED` only if all gates pass.

No C3 result file is committed on `main`; this paper-to-code mapping is a
reproduction plan and source contract, not a completed table reproduction.

## Figure 3, Figure 4, and Table 6 — C4

`repro/src/claim4_faithful.py` targets:

- Figure 3's 18-cell synthetic sparse/contamination regime at `n=500`, `d=50`
- real Boston data with 20 trials at seven contamination levels
- an RBF RVM with all 506 covariates as centers (`d=n`)
- homoscedastic, joint ARD, Student-t, and Huber comparisons
- a fail-closed Huber convergence and normalized-gradient check

The paper does not publish every split seed, scalar lengthscale, or exact Huber
solver setting. Those implementation choices are declared in
`.openresearch/artifacts/claim4_faithful/method.md`. Since the generated C4
outputs are not committed, C4 is currently blocked. The older
`verify_joint_ard_robust_scale.py` uses a synthetic one-dimensional Boston-scale
signal and is historical proxy evidence only.
