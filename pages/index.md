# Joint Model and Data Sparsification — reproduction status

This logbook records an independent reproduction and audit of
*Joint Model and Data Sparsification via the Marginal Likelihood* (ICML 2026,
arXiv:2605.29908v1).

## Current evidence

| Track | Status | Short explanation |
|---|---|---|
| C1 | `VERIFIED_SCOPED_MIXED` | Exactly ten paper-scale routes: nine support, Protein is adverse and retained. |
| C2 | `VERIFIED_SCOPED_EXACT` | Conjugacy and four update-family audits pass, including independent mutation checks. |
| C3 | `BLOCKED` | Table-3 producer exists; durable result output is not committed. |
| C4 | `BLOCKED` | Faithful Figure-3/Figure-4 producer exists; durable result output is not committed. |

Start with the repository-level [README](../README.md),
[claim-evidence map](../CLAIM_EVIDENCE.md), and
[paper evidence map](../docs/paper_evidence.md). The detailed paper-scale C1
report is [Claim 1 — exactly ten routes](claim-1-paper-scale-exactly-10/page.md),
and the equation-level audit is [Claim 2 — all update families](claim-2-all-schemes/page.md).

## Reproduction boundary

The committed evidence supports scoped statements about the implementation and
the retained finite-budget results. It does not establish exact parity with
unreleased author experiment code, universal empirical superiority, or a
completed reproduction of every table and figure.
