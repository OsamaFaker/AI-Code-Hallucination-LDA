# Option 3: projection as the primary analysis, 70-study refit as a sensitivity analysis

After the second-rater reconciliation, four studies were added as primary studies:
B022 → S72, B038 → S73, B068 → S74 and B157 → S75.

- **Primary analysis (`primary_projection/`):** the frozen 66-study models reported in the
  manuscript are kept unchanged. S72–S75 are assigned to the existing topics by out-of-sample
  inference. This is identical to Option 1; see `../option1_projection/README.md` for the method
  and caveats.
- **Sensitivity analysis (`sensitivity_refit_70/`):** the topic-number search, candidate
  selection, robustness checks and cross-representation comparison (Stages 3–7) were re-run on
  all 70 studies. The configuration was kept frozen from the 66-study Stages 1–2:
  dictionary no_below=6 and no_above=0.40; metadata HF-B unigram with alpha=1.0 and eta=auto;
  full text HF-A unigram with alpha=auto and eta=auto; 20 passes and 200 iterations. The aim is
  to show how much the topic structure depends on refitting with the added studies.

## 1. Primary analysis: projection onto the frozen 66-study models

| | Manuscript (66) | 70 (projected) |
|---|---|---|
| Metadata dominant-study counts T0–T3 | 22 / 16 / 15 / 13 | 22 / 19 / 15 / 14 |
| Full-text dominant-study counts FT0–FT3 | 17 / 8 / 16 / 25 | 17 / 9 / 17 / 27 |
| Change in topic prevalence | — | ≤ 1.1 percentage points |
| Cross-representation ARI / NMI | 0.2384 / 0.2738 | 0.1995 / 0.2470 |
| Permutation p(ARI) / p(NMI) | ≈ 0.0001 / ≈ 0.0001 | 0.0001 / 0.0001 |

| Study | Metadata (max prob) | Full text (max prob) |
|---|---|---|
| S72 | T1 (0.405; T3 0.396) | FT1 (0.409) |
| S73 | T1 (0.364) | FT3 (0.419) |
| S74 | T1 (0.559) | FT2 (0.493) |
| S75 | T3 (0.563) | FT3 (0.603) |

The projected assignments have low confidence (maximum probability 0.36–0.60), and some fit
poorly on meaning. They should be reported as tentative.

## 2. Sensitivity analysis: refitting on 70 studies

### 2.1 Topic-number search and final model (k=4)

| | Metadata 66 | Metadata 70 | Full text 66 | Full text 70 |
|---|---:|---:|---:|---:|
| Finalists after Pareto screening | {2,3,4,5} | {2,3,4,5} | {2,3,4,5} | {2,3,4,5} |
| Structural-medoid seed (k=4) | 1212 | 1818 | 505 | 1717 |
| Vocabulary | 208 | 225 | 1,503 | 1,583 |
| Mean C_v (SD) | 0.3584 (0.0485) | 0.3655 (0.0399) | 0.2957 (0.0271) | 0.2843 (0.0195) |
| Mean C_NPMI (SD) | −0.1638 (0.0146) | −0.1550 (0.0152) | −0.2512 (0.0166) | −0.2487 (0.0194) |
| Cross-seed stability (SD) | 0.5815 (0.0513) | 0.5693 (0.0444) | 0.5913 (0.0296) | 0.5890 (0.0336) |
| Topic diversity (top-25) | 0.8490 | 0.8410 | 0.9070 | 0.9105 |
| Zero-dominance / thin topics | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Dominant-study counts | 22/16/15/13 | 16/27/16/11 | 17/8/16/25 | 16/13/24/17 |

Applied to 70 studies, the frozen selection rules give the same finalist set and keep k=4
eligible.

### 2.2 Correspondence with the 66-study topics

Topics were matched by Hungarian alignment on Jensen-Shannon distance over the shared
vocabulary (`results/comparison_66_vs_70/`).

**Metadata.** All four 66-study themes can still be recognised.

| 66-study topic | JS similarity | Dominant studies 66 → 70 |
|---|---:|---|
| T0 API/Code Hallucination | 0.786 | 22 → 16 |
| T1 AI-Generated Feedback in Programming Education | 0.620 | 16 → 11 |
| T2 Developer Trust and Experience | 0.689 | 15 → 16 |
| T3 Empirical Code Correctness and Testing | 0.723 | 13 → 27 |

On the 66 common studies, 44 of 66 (66.7%) keep their aligned dominant topic (ARI 0.344,
NMI 0.435). In the refit, S72, S73 and S75 fall under the T3-like topic and S74 under the
T1-like topic.

**Full text.** The topics are reorganised more strongly. The matched JS similarity is
0.557–0.663, and 33 of 66 studies keep their aligned dominant topic (ARI 0.150, NMI 0.249).
Each added study is absorbed almost entirely by one topic (probability 0.60–1.00). Their
distinctive terms enter those topics' top-term lists: "bridge" and "refinement" from S75, and
"leetcode" and "humaneval".

**Reference point.** How much do assignments move from re-seeding alone? The frozen 66-study
model was compared with the other 19 definitive seeds fitted on the same 66 studies:

| | Re-seeding on the same 66 studies: ARI median (range) | 66 vs 70 refit: ARI |
|---|---|---:|
| Metadata | 0.294 (0.034–0.566) | 0.344 |
| Full text | 0.207 (0.105–0.314) | 0.150 |

The shift caused by adding four studies is the same size as the variation the 66-study analysis
already shows across seeds. The added studies expose existing assignment sensitivity rather than
create a new instability.

### 2.3 Robustness checks (k=4)

| | Metadata 66 | Metadata 70 | Full text 66 | Full text 70 |
|---|---:|---:|---:|---:|
| 80% subsampling: JS similarity, mean (SD) | 0.812 (0.032) | 0.772 (0.038) | 0.810 (0.038) | 0.814 (0.034) |
| 80% subsampling: ARI, mean (SD) | 0.806 (0.091) | 0.551 (0.125) | 0.799 (0.099) | 0.738 (0.101) |
| Training effort (100 passes / 2,000 iterations): ARI | 0.929 | 0.810 | 0.856 | 0.783 |
| Dictionary neighbours: ARI | 0.236 / 0.152 | 0.210 / 0.325 | 0.284 / 0.230 | 0.088 / 0.181 |
| Length vs confidence, Pearson r (p) | — | — | 0.358 (0.0031) | 0.280 (0.019) |
| Length-balanced model: JS / ARI / NMI | — | — | 0.938 / 0.945 / 0.936 | 0.933 / 0.849 / 0.852 |

### 2.4 Cross-representation comparison (70-study refits)

| | 66 | 70 refit |
|---|---:|---:|
| Document-level ARI / NMI | 0.2384 / 0.2738 | 0.0792 / 0.1629 |
| Permutation p(ARI) / p(NMI) | ≈ 0.0001 / ≈ 0.0001 | 0.0028 / 0.0007 |
| Shared vocabulary | 19 | 21 |

## 3. Suggested reading for the manuscript

- The 66-study topic structure, labels and values stay the primary result. The four added
  studies are projected onto it, and their assignments have low confidence.
- Refitting on 70 studies keeps the same candidate set (k ∈ {2,3,4,5}) and similar model-quality
  metrics. In the metadata the four themes remain recognisable. Document-level assignments shift
  by an amount comparable to re-seeding alone. In the full text the topics reorganise more, and
  cross-representation agreement weakens, although it stays above chance.
- This supports the manuscript's existing caution: the topics characterise corpus-level lexical
  structure, and document-level assignments are only moderately robust.

## 4. Provenance and reproduction

- The extraction of the 66 studies was re-run first and reproduced the frozen texts and metadata
  byte for byte. Both frozen 66-study final models also reproduce exactly.
- An independent earlier 70-study run (`Minor_Revision/Rater_5/02/LDA_70_studies`) agrees with
  this refit. The metadata results are identical. The full-text results have identical medoid
  seeds and dominant counts, and differ only at the fourth decimal; that run used the Springer
  version of record of S75 instead of the preprint used here.
- `sensitivity_refit_70/` is a self-contained workspace. Every script resolves paths relative to
  its own folder, so running `python src/stage3_sweep.py` and the later stages from inside it
  reproduces the refit. It needs the 70 local full texts in `sensitivity_refit_70/extraction/fulltext/`,
  which are git-ignored and never redistributed. Its `src/` is the repository code plus three
  70-study adjustments: the corpus-size asserts in `doc_length_audit.py` and `run_lemma_audits.py`,
  and the k=4 seeds and counts in `stage7_cross_representation_v2.py`. It also adds
  `compare_66_vs_70.py`. The Stage 1–2 sweep files in its `results/` are the frozen 66-study
  files, used only to rebuild the frozen configuration.
- `sensitivity_refit_70/human_validation_packets_70/` holds blinded rater packets for the
  70-study finalists. The human evaluation in the manuscript was done on the 66-study models.
  Do not give raters the ANSWER_KEY files.
