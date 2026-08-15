# Reproduction status — Joint Model and Data Sparsification

**Repository:** `MachineLearning-Nerd/icml26-joint-ard-sparsification`
**Paper:** arXiv:2605.29908v1 / OpenReview `vMcu1h3fOV`
**Status date:** 2026-08-15
**Default branch:** `main`

## Current verdicts

| Track | Status | Evidence boundary |
|---|---|---|
| C1 — paper-scale sparsification and robustness | `VERIFIED_SCOPED_MIXED` | 10 routes, 360 rows, 9 supporting and 1 adverse (Protein); all routes retained. |
| C2 — conjugacy and update families | `VERIFIED_SCOPED_EXACT` | Primary 6-case and independent 7-case deterministic formula audits pass; ℓ1 θ remains iterative. |
| C3 — Table 3 quantitative targets | `BLOCKED` | Producer and contract are present, but no durable C3 result bundle is committed. |
| C4 — Figure 3 / real Boston Figure 4 | `BLOCKED` | Faithful producer and checker are present, but no durable C4 result bundle is committed. |

## C1 committed evidence

- `approaches_executed=10`
- routes `1..10` occur exactly once; route 11 is rejected
- `360` raw rows are committed
- `approaches_supported=9`
- `approaches_adverse_or_mixed=1`
- Protein remains adverse for predictive RMSE while retaining outlier-recall and sparsity signals
- independent verifier: `repro/src/verify_claim1_paper_scale.py`
- primary report: `CLAIM1_PAPER_SCALE_REPORT.md`

The C1 numbers are finite-budget evidence from a clean-room implementation.
They are not exact parity with unavailable author experiment code and do not
support a universal “always improves RMSE” statement.

## C2 committed evidence

- conjugacy identities are checked in both data and parameter space
- EM, MacKay, ℓ2-IRLS, and ℓ1-IRLS families are audited
- primary formula mutations: `12/12` rejected
- independent numeric mutations: `35/35` rejected
- independent ℓ1 mutations: `42/42` rejected
- source-semantic mutations: `5/5` rejected
- the ℓ1 θ subproblem is explicitly iterative convex; its γ/λ map-back is closed form

## Pending tracks

C3 and C4 are intentionally fail-closed. Their code and source contracts are
committed, but generated outputs are not. Do not report those claims as
reproduced until the output files, hashes, and independent checks are committed
and the status table is updated.

## Verification command

```bash
.venv/bin/python verify_final.py
```

See [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md) for the complete production path
from paper claim to script, artifact, and verdict.
