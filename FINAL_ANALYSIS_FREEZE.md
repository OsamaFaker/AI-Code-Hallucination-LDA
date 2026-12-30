# Final Analysis Freeze

This repository's LDA analysis is frozen at the values recorded in
`reports/FROZEN_MANUSCRIPT_VALUES.md`, the single canonical values table
every narrative report agrees with. Final models: metadata k=4 (structural-medoid
seed 1212), full text k=4 (structural-medoid seed 505).

## Checksums

SHA-256 of the frozen numerical source files (also in `FREEZE_SHA256.txt`):

```
c275bd4c2840194319ed2d46719642cd0e07f37633219ede70250684a67908e5  reports/FROZEN_MANUSCRIPT_VALUES.md
7d33dbc4b3d2e4bb46eaa46e55c5d36cff603057e2bca604b02e7ec79aa53594  corpus/corpus_manifest.csv
895bfa05981ae4a030df16d7a9ed9ced10b79435d1de5cea3b070ad4065ba4f1  corpus/primary_studies_manifest.csv
c96a80de96e6743ae212571e52988efba3ccc0e4e798e6117ce8290f30efae50  results/metadata/k_sweep_summary.csv
a5bf86b4fa206db5466c0698ce48736e6f4494e064496987836d216967755194  results/metadata/k_sweep_by_seed.csv
29a18327ea7742d3498caa727e4948c497c4645e7a772532c8b7f051b1f55394  results/fulltext/k_sweep_summary.csv
a97a1c7ba98e103728ca1824694e5ce7235f89fec77a0779287f24f4e8d0b940  results/fulltext/k_sweep_by_seed.csv
158c01f1a5aefe1f67def6862f9f53aad402dec6edf5ce2f126fe950294fa822  results/cross_representation/contingency_matrix.csv
18580976688c3902b6fc059343fa420e150735861199aee49365256fc8d09652  results/cross_representation/permutation_test.csv
fff67d797889408f0d1e67e05f27bb1c12d52b3b147d19d65f20e584661f47e4  results/cross_representation/intersection_analysis.csv
```

Recompute and compare with:

```bash
sha256sum -c FREEZE_SHA256.txt
```

## Statement of record

Values and topic labels in `reports/FROZEN_MANUSCRIPT_VALUES.md` are frozen.
Any future change to a reported value or label requires a new dated entry
here and a corresponding checksum update. See `src/verify_frozen_outputs.py`
for an automated check of internal consistency between the files above and
the narrative reports.

## Addendum, 2026-12-30: 70-study update

The second-rater reconciliation added four primary studies (S72–S75). The frozen
66-study values and labels above are **unchanged**. The update is kept
separately in `update_70/`. In the adopted approach, the four studies are projected onto
the frozen models, and a full-protocol re-run on 70 studies serves as a sensitivity
analysis (see `README.md` §22).

## Addendum, 2026-12-30: line endings of the checksummed files

The first checksums of the nine CSV files were calculated on Windows copies with CRLF line
endings, so they did not match the files as stored in the repository (LF). The checksums above
were recalculated for the stored files. The two versions differ only in their line endings; no
value was changed. `.gitattributes` now keeps LF line endings on every system.
