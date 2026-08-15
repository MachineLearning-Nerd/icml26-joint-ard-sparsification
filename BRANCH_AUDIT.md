# Branch audit and normalization plan

The repository originally exposed a default `master` branch and experiment
branches named `orx/...`. Those names described the automation that created a
branch, not the scientific purpose of the work. The normalized refs below keep
the experiment history while making each branch's role visible.

`main` is based on the cumulative branch because it contains the latest
committed C1/C2 implementation and the C3/C4 protocol tracks. The old
`master` tip is preserved as a dated release snapshot.

| Original ref | Source tip before rewrite | Normalized ref | Canonicalized tip after identity rewrite | Purpose |
|---|---|---|---|---|
| `orx/final-cumulative-regression-ordering` | `4b17a2943ab7bfbaf0da7b4260ee9b09be9da00e` | `main` | `0889610df427d7dc98a981358ad92cb7f039badb` | Cumulative campaign line and default branch |
| `master` | `f73e1fe1186ca82054062df5dff115b8dcd75390` | `release/logbook-snapshot-2026-07-23` | `365f32138571beed6c21e77838245334ce0328ff` | Last pre-cumulative public logbook snapshot |
| `orx/frozen-5-8-baseline` | `4cd204e9e1ad911f623f0849588b8ef5b48e4463` | `evidence/frozen-baseline` | `59a185801ae6e5d38e93c2924f762b0a5edff396` | Frozen environment and provenance baseline |
| `orx/claim-3-conservative-safeguard-endpoint` | `a9074bd1dcc516c64d7c5f9859a5818eceb7b547` | `evidence/claim-3-conservative-endpoint` | `a43bf86a036b35967971cb437d5e771239ccc3c9` | Conservative Table-3 protocol endpoint |
| `orx/claim-3-mackay-eta-0-02` | `4f0e33c038964f2d334a4da9dc27a4032e0a9fbf` | `evidence/claim-3-mackay-eta` | `38a1577f39d74bc95f517f6b2fce2190b1d3da3a` | MacKay Table-3 protocol experiment |
| `orx/claim-3-paper-order-rff-preprocessing` | `4f10741d2205f6a43c3515d3e309262da5cef5a2` | `evidence/claim-3-paper-order-rff` | `06c10d61dba94fb1b2b032945eea7d531df64a69` | Paper-order RFF preprocessing correction |
| `orx/claim-4-bounded-cpu-thread-pools` | `c48010ee53530945dcfa94078d6531515fb14902` | `evidence/claim-4-bounded-thread-pools` | `e9a7b4cf5610e11386ce28880cc4d6e32c931a8c` | Reproducible bounded BLAS/thread configuration |
| `orx/claim-4-convergent-huber-irls-baseline` | `c48010ee53530945dcfa94078d6531515fb14902` | `evidence/claim-4-convergent-huber` | `e9a7b4cf5610e11386ce28880cc4d6e32c931a8c` | Huber convergence baseline at the same cumulative tip |
| `orx/claim-4-faithful-figure-3-and-boston-rvm` | `ca223478bb73c1d300e6eae644a0440cf031512f` | `evidence/claim-4-faithful-figure3-boston` | `7baced92ed23065ee6fe7a89baae3e0fe0d5115d` | Faithful Figure-3/Figure-4 implementation |
| `orx/claim-4-full-basis-with-converged-huber-loss-irl` | `a3e1edeecee621b60d4677fd937a79676f6fab48` | `evidence/claim-4-full-basis-huber` | `f7ac738d2e37c695833e75304a429200f1eb3f1c` | Full-basis RVM and converged Huber variant |
| `orx/claim-4-paper-exact-full-506-center-rvm-basis` | `a70c32ed9cdba4f5da8d272664c8fb5372cf5b73` | `evidence/claim-4-paper-exact-full-basis` | `efd29c71abdeb339b2f9c16a4771c6142739cb51` | Exact 506-center RVM basis variant |
| `orx/claim-4-safeguarded-rvm-and-converged-huber` | `8efdb18e73a3eab8c3b60c9a077b6e9e97cb0698` | `evidence/claim-4-safeguarded-rvm` | `1756cbc1a52b5e96f551f5b3a39dbddaa555685f` | Safeguarded RVM and Huber convergence gates |

## Normalization policy

- Every normalized branch is pushed under the `MachineLearning-Nerd` owner.
- `orx` is removed from public branch names; experiment purpose is retained.
- The two branches at `c48010e` are intentionally preserved because they were
  separate experiment labels even though their cumulative tips coincide.
- All reachable commit author and committer identities are rewritten to the
  canonical project identity:
  `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>`.
- A pre-normalization bundle was verified at
  `/tmp/icml119-pre-normalization.bundle` before the history rewrite.
- The tip column records the point immediately after identity normalization;
  later documentation-only commits may advance `main`. Published refs are
  checked again by `verify_final.py` and by the fresh-clone readback.
