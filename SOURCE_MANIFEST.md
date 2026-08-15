# Source and artifact manifest

All external research inputs used by the committed evidence are listed here.
Hashes are included so a later run can distinguish a source change from a code
change.

## Paper

- title: *Joint Model and Data Sparsification via the Marginal Likelihood*
- authors: Alexander Timans; Thomas Möllenhoff; Christian A. Naesseth; Mohammad Emtiyaz Khan; Eric Nalisnick
- arXiv: <https://arxiv.org/abs/2605.29908>
- version used for paper metadata: `2605.29908v1`
- OpenReview: <https://openreview.net/forum?id=vMcu1h3fOV>
- DOI: `10.48550/arXiv.2605.29908`
- local PDF text extraction: `docs/paper.txt`
- local PDF text extraction SHA-256: `052cfa4db9bc8ccdbee8221cd9c335354adf0c98c85f92635c12ad4e5c0dc6d8`
- local ar5iv HTML source: `.openresearch/artifacts/source/2605.29908.html`
- ar5iv source URL: <https://ar5iv.labs.arxiv.org/html/2605.29908>
- ar5iv source SHA-256: `0a3ed827e899a92f2ed3b1e877ea2f6456ec3d827af184045acac3b8ebd4cb49`
- audited source scope for C2: Sections 3.1–3.2, Appendix B.2–B.7, equations 3–7, 10, and 17–70

## Author implementation

- repository: <https://github.com/alextimans/robust-sbl>
- pinned commit: `58908b880b1367dd417b34160b8e324c54b44e42`
- audit result: the pinned public repository exposes its paper-facing README and
  license but no executable experiment implementation; C1/C3/C4 therefore use
  clean-room, equation- and protocol-based implementations.

## Data and protocol pins

- C1 data loaders and source digests: `repro/src/claim1_datasets.py`
- C1 raw route evidence: `outputs/claim1_paper_scale/`
- C1 validation SHA-256: `26e587d679b888dcbc3b856c25606a2eabee476252a5f373ac500f04c4d2c6d9`
- C1 Route-7 sensitivity SHA-256: `b800289ffdf93a0d93037075347cf544faf7711d27002d1d6e7e340b2e3fff88`
- C1 evidence archive: `evidence/claim1_paper_scale_bundle.zip` and `outputs/claim1_paper_scale_bundle.zip`
- C1 evidence archive SHA-256 (both ZIPs): `b33cf6fbe9e95ae97bcb1004bfe98c3703ec69db353a8cdb53e1238bde2eff53`
- C4 expected Boston canonical matrix SHA-256: `fbad0e4a24f9e92621c27514aaeb6cac06f355038b2c4529315e66a670713b10`

## Historical judge snapshot

`.openresearch/artifacts/live_state/verdict_snapshot.json` records the
campaign-era external verdict snapshot. It is historical context, not a
substitute for the local fail-closed checks. Its own dataset revision and hash
remain in that file.
