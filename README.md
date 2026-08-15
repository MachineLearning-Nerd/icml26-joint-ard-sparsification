---
title: "ICML 2026 — Joint Model and Data Sparsification via the Marginal Likelihood"
emoji: ✂️
colorFrom: yellow
colorTo: red
sdk: static
pinned: false
tags:
  - icml2026
  - reproducibility
  - sparse-bayesian-learning
  - ard
  - robust-regression
---

# Joint Model and Data Sparsification via the Marginal Likelihood

Independent reproduction and evidence audit for the ICML 2026 paper by
Alexander Timans, Thomas Möllenhoff, Christian A. Naesseth, Mohammad Emtiyaz
Khan, and Eric Nalisnick.

Canonical repository: <https://github.com/MachineLearning-Nerd/icml26-joint-ard-sparsification>

This repository is a clean-room reproduction and audit. It is not the
authors' official implementation. The author implementation link cited by the
paper is pinned in [SOURCE_MANIFEST.md](SOURCE_MANIFEST.md).

## Paper

- **Title:** Joint Model and Data Sparsification via the Marginal Likelihood
- **Authors:** Alexander Timans, Thomas Möllenhoff, Christian A. Naesseth, Mohammad Emtiyaz Khan, Eric Nalisnick
- **Venue:** ICML 2026, PMLR 306
- **Paper:** [arXiv:2605.29908](https://arxiv.org/abs/2605.29908)
- **OpenReview:** [vMcu1h3fOV](https://openreview.net/forum?id=vMcu1h3fOV)
- **DOI:** [10.48550/arXiv.2605.29908](https://doi.org/10.48550/arXiv.2605.29908)
- **Current paper version audited here:** arXiv v1

The paper extends sparse Bayesian learning / automatic relevance determination
by learning feature precisions and per-sample noise variances together. The
resulting Gaussian model preserves conjugacy while offering both model
sparsification and data-point down-weighting.

## Claim status at `main`

Statuses below describe the committed evidence in this repository as of
2026-08-15. They are deliberately narrower than the paper's claims.

| Claim | Evidence status | What is actually established |
|---|---|---|
| C1 — joint model and data sparsification | `VERIFIED_SCOPED_MIXED` | Exactly ten paper-scale routes are committed: nine support the scoped checks and Protein is retained as one adverse predictive route. |
| C2 — conjugacy and four update families | `VERIFIED_SCOPED_EXACT` | Six primary and seven independent deterministic cases check conjugacy, EM, MacKay, ℓ2-IRLS, and ℓ1-IRLS map-back equations. The ℓ1 θ subproblem remains iterative convex. |
| C3 — Table 3 reductions and sample ESS | `BLOCKED` | The protocol producer exists, but its durable `outputs/claim3_table3/results.json` is not committed; the author experiment code is unavailable. |
| C4 — Figure 3 regime and real-Boston Figure 4 | `BLOCKED` | The faithful producer and fail-closed checker exist, but no committed `outputs/claim4_faithful` bundle exists. The older synthetic Boston-scale proxy is not an exact Figure 4 reproduction. |

The exact claim-to-code-to-artifact paths are documented in
[CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md). The paper section and equation mapping
is in [docs/paper_evidence.md](docs/paper_evidence.md).

## Quick start

Use Python 3.12 or a compatible recent Python release:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Run the committed, fast evidence checks:

```bash
.venv/bin/python verify_final.py
.venv/bin/python repro/src/verify_claim1_paper_scale.py
.venv/bin/python repro/src/verify_claim2_all_schemes.py \
  --paper-html .openresearch/artifacts/source/2605.29908.html
.venv/bin/python repro/src/audit_claim2_all_schemes_independent.py \
  --paper-html .openresearch/artifacts/source/2605.29908.html \
  --primary repro/src/verify_claim2_all_schemes.py
```

The full campaign is intentionally not part of the default verification
because C1 regeneration is long and C3/C4 require dataset access and produce
large, reviewable artifacts:

```bash
.venv/bin/python repro/src/run_campaign.py
```

That command is a research campaign, not a claim that every paper table or
figure is already reproduced. Read the resulting JSON assessment before
interpreting it.

## How each claim is produced

### C1 — exactly ten paper-scale routes

`repro/src/claim1_paper_scale.py` produces one synthetic route and nine tabular
routes under the frozen paper-scale protocol. It writes 360 raw rows to
`outputs/claim1_paper_scale/`. `repro/src/verify_claim1_paper_scale.py` then
checks route numbering, seed/condition coverage, CSV hashes, summary
recomputation, and the retained Protein sensitivity result.

The committed result is nine supporting routes and one adverse route. Protein
is not removed, relabeled, or averaged away. This supports a finite-budget
reproduction result; it does not establish universal superiority or exact
parity with unreleased author code.

### C2 — equation-level update-family audit

`repro/src/verify_claim2_all_schemes.py` independently computes the Gaussian
data-space and parameter-space forms, checks determinant/conjugacy identities,
and audits the EM, MacKay, ℓ2-IRLS, and ℓ1-IRLS update families. The
double-ℓ1 θ solve is an iterative convex subproblem; only its γ/λ map-back
updates are closed form.

`repro/src/audit_claim2_all_schemes_independent.py` re-derives the same checks
with different shapes and seeds, including mutation rejection and an
independent ℓ1 KKT/epigraph audit. Both scripts pin the audited ar5iv source
hash in [SOURCE_MANIFEST.md](SOURCE_MANIFEST.md).

### C3 — Table 3 protocol

`repro/src/claim3_table3.py` is the producer for Energy, Carbon, and Protein,
using the paper's documented contamination protocol and a conservative
Appendix-D.1 endpoint. It writes `outputs/claim3_table3/results.json` when
run. Its own assessment is fail-closed: it reports `VERIFIED` only when all
paper reduction/ESS targets, convergence, ESS bounds, and integrity checks
pass; otherwise it reports `BLOCKED`.

No generated C3 result is committed on `main`, so C3 is currently blocked in
this repository. This is intentional and is not a missing README claim.

### C4 — Figure 3 and Figure 4 protocol

`repro/src/claim4_faithful.py` is the producer for the 18-cell synthetic
Figure-3 audit and the real Boston Figure-4 protocol. It is paired with
`repro/src/verify_claim4_faithful.py`, which checks the 20×7 Boston design,
dataset digest, noise-control invariant, Huber stationarity, summary
recomputation, and mutation rejection.

The earlier `repro/src/verify_joint_ard_robust_scale.py` result is retained as a
historical synthetic one-dimensional Boston-scale proxy. It must not be cited
as the paper's real Boston experiment. The faithful C4 outputs are not yet
committed on `main`, so C4 remains blocked.

## Repository map

| Path | Purpose |
|---|---|
| `repro/src/` | Reproduction producers, closed-form audits, and fail-closed verifiers |
| `repro/tests/` | Focused unit and artifact-integrity tests |
| `outputs/claim1_paper_scale/` | Committed C1 raw rows, validation, and sensitivity evidence |
| `evidence/` | C1 machine-readable bundle and archive |
| `.openresearch/artifacts/` | Historical paper source, claim contracts, and judge snapshot |
| `docs/paper_evidence.md` | Paper-section/equation to code/result mapping |
| `CLAIM_EVIDENCE.md` | Claim production paths and limitations |
| `SOURCE_MANIFEST.md` | Paper, author-repository, source, and artifact pins |
| `BRANCH_AUDIT.md` | Original branch lineage and normalized branch purposes |
| `STATUS.md` | Current scoped status and reproducibility boundary |

## Branches

`main` is the cumulative experiment line. Historical `orx/*` refs are
normalized into readable `evidence/*` branches; the exact mapping and source
tips are recorded in [BRANCH_AUDIT.md](BRANCH_AUDIT.md). Branch names describe
experiment purpose, not paper authorship or claim strength.

## Citation

For the paper, cite the authors using [CITATION.cff](CITATION.cff) or:

> Alexander Timans, Thomas Möllenhoff, Christian A. Naesseth, Mohammad Emtiyaz Khan, and Eric Nalisnick. “Joint Model and Data Sparsification via the Marginal Likelihood.” ICML 2026, PMLR 306. arXiv:2605.29908, 2026.

For this reproduction repository, cite `MachineLearning-Nerd` and preserve the
paper citation as the preferred citation. The software attribution and
canonical Git identity are recorded in `CITATION.cff`.

## Thank you

Thank you to Alexander Timans, Thomas Möllenhoff, Christian A. Naesseth,
Mohammad Emtiyaz Khan, and Eric Nalisnick for the paper, its detailed
derivations, and the public research record that made this independent audit
possible. This repository is an independent reproduction effort and does not
represent the authors' official code or endorsement.

## License and provenance

The paper and author repository retain their own licenses and attribution. The
reproduction code in this repository is maintained by `MachineLearning-Nerd`;
see the repository history and [SOURCE_MANIFEST.md](SOURCE_MANIFEST.md) for
provenance boundaries.
