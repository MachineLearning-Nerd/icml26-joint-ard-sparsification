# Branch audit and normalization plan

The repository originally exposed a default `master` branch and experiment
branches named `orx/...`. Those names described the automation that created a
branch, not the scientific purpose of the work. The normalized refs below keep
the experiment history while making each branch's role visible.

`main` is based on the cumulative branch because it contains the latest
committed C1/C2 implementation and the C3/C4 protocol tracks. The old
`master` tip is preserved as a dated release snapshot.

| Original ref | Original tip | Normalized ref | Purpose |
|---|---|---|---|
| `orx/final-cumulative-regression-ordering` | `4b17a2943ab7bfbaf0da7b4260ee9b09be9da00e` | `main` | Cumulative campaign line and default branch |
| `master` | `f73e1fe1186ca82054062df5dff115b8dcd75390` | `release/logbook-snapshot-2026-07-23` | Last pre-cumulative public logbook snapshot |
| `orx/frozen-5-8-baseline` | `4cd204e9e1ad911f623f0849588b8ef5b48e4463` | `evidence/frozen-baseline` | Frozen environment and provenance baseline |
| `orx/claim-3-conservative-safeguard-endpoint` | `a9074bd1dcc516c64d7c5f9859a5818eceb7b547` | `evidence/claim-3-conservative-endpoint` | Conservative Table-3 protocol endpoint |
| `orx/claim-3-mackay-eta-0-02` | `4f0e33c038964f2d334a4da9dc27a4032e0a9fbf` | `evidence/claim-3-mackay-eta` | MacKay Table-3 protocol experiment |
| `orx/claim-3-paper-order-rff-preprocessing` | `4f10741d2205f6a43c3515d3e309262da5cef5a2` | `evidence/claim-3-paper-order-rff` | Paper-order RFF preprocessing correction |
| `orx/claim-4-bounded-cpu-thread-pools` | `c48010ee53530945dcfa94078d6531515fb14902` | `evidence/claim-4-bounded-thread-pools` | Reproducible bounded BLAS/thread configuration |
| `orx/claim-4-convergent-huber-irls-baseline` | `c48010ee53530945dcfa94078d6531515fb14902` | `evidence/claim-4-convergent-huber` | Huber convergence baseline at the same cumulative tip |
| `orx/claim-4-faithful-figure-3-and-boston-rvm` | `ca223478bb73c1d300e6eae644a0440cf031512f` | `evidence/claim-4-faithful-figure3-boston` | Faithful Figure-3/Figure-4 implementation |
| `orx/claim-4-full-basis-with-converged-huber-loss-irl` | `a3e1edeecee621b60d4677fd937a79676f6fab48` | `evidence/claim-4-full-basis-huber` | Full-basis RVM and converged Huber variant |
| `orx/claim-4-paper-exact-full-506-center-rvm-basis` | `a70c32ed9cdba4f5da8d272664c8fb5372cf5b73` | `evidence/claim-4-paper-exact-full-basis` | Exact 506-center RVM basis variant |
| `orx/claim-4-safeguarded-rvm-and-converged-huber` | `8efdb18e73a3eab8c3b60c9a077b6e9e97cb0698` | `evidence/claim-4-safeguarded-rvm` | Safeguarded RVM and Huber convergence gates |

## Normalization policy

- Every normalized branch is pushed under the `MachineLearning-Nerd` owner.
- `orx` is removed from public branch names; experiment purpose is retained.
- The two branches at `c48010e` are intentionally preserved because they were
  separate experiment labels even though their cumulative tips coincide.
- All reachable commit author and committer identities are rewritten to the
  canonical project identity:
  `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>`.
- A pre-normalization bundle is retained outside the repository before any
  history rewrite. The final published branch tips are recorded in the
  post-push update to this file.
