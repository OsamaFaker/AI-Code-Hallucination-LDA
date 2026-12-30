# RQ5 LDA after adding S72–S75: results report (recommended approach)

**Approach.** The primary analysis keeps the manuscript's frozen 66-study LDA models. The four
studies added after the second-rater reconciliation (S72–S75) are assigned to those models by
out-of-sample projection. The sensitivity analysis is the complete pre-registered protocol
(Stages 1–7) re-run on all 70 studies. A refit with the frozen 66-study configuration is reported
as a secondary sensitivity check (§3.6).

Added studies (reconciliation IDs → study IDs):

| ID | Study | Year |
|---|---|---|
| S72 (B022) | Program Code Generation with Generative AIs | 2024 |
| S73 (B038) | Guiding ChatGPT for Better Code Generation: An Empirical Study | 2024 |
| S74 (B068) | Large Language Models can Help with Biostatistics and Coding Needed in Radiology Research | 2025 |
| S75 (B157) | AI-Assisted Programming with Test-Based Refinement (author preprint used) | 2025 |

---

## 1. Summary of findings

1. **The primary topic structure is unchanged.** The 66-study models, the four metadata topics
   (T0–T3), the four full-text topics (FT0–FT3), their labels and the human evaluation all stay
   valid. Projecting S72–S75 changes topic prevalence by at most 1.1 percentage points.
2. **The four added studies sit at the margins of the existing themes.** Their projected
   dominant-topic probabilities are 0.36–0.60, while many original studies exceed 0.8.
   - In the metadata, three of them are assigned to T1 and one to T3.
   - In the full text, two are assigned to FT3, one to FT1 and one to FT2.
3. **The re-run on 70 studies supports the same model-selection outcome.**
   - Applied to 70 studies, the full protocol yields the same finalists (k ∈ {2,3,4,5}) for
     both representations.
   - It yields comparable quality metrics; for example, metadata cross-seed stability is 0.582
     versus 0.582.
   - It changes one preprocessing decision: metadata HF-A instead of HF-B.
4. **The metadata themes are reproduced on 70 studies; the full-text themes are less stable.**
   - Metadata: the re-run topics align with all four manuscript topics (JS similarity
     0.61–0.78), and 50 of the 66 common studies (75.8%) keep their topic. This is more than
     re-seeding alone produces on the original corpus.
   - Full text: the topics reorganise more (JS 0.56–0.66; 50% of studies keep their topic).
   - Cross-representation agreement weakens, but stays above chance.
5. **This is consistent with the manuscript's existing caveats.** The topics characterise
   corpus-level lexical structure, document-level assignments are only moderately robust, and
   the full-text representation is a sensitivity analysis.

---

## 2. Primary analysis: projection onto the frozen 66-study models

### 2.1 Method

The frozen final models were rebuilt and checked against the frozen dominant-study counts: an
exact match ([22, 16, 15, 13] and [17, 8, 16, 25]).

- Metadata: k=4, seed 1212, HF-B unigram, no_below=6, no_above=0.40, α=1.0, η=auto.
- Full text: k=4, seed 505, HF-A unigram, same dictionary thresholds, α=η=auto.
- Training: 20 passes and 200 iterations.

S72–S75 were prepared with the unchanged Stage-0 extraction and preprocessing code, and turned
into bags of words with the frozen 66-study dictionary. Their topic distributions were inferred
with the frozen models, 20 times each. The dominant topic was identical in every draw.

### 2.2 Topic prevalence and dominant studies (70 studies)

| Topic | Dominant studies 66 → 70 | Prevalence 66 → 70 |
|---|---|---|
| T0 API/Code Hallucination: Benchmarks and Mitigation | 22 → 22 | 29.2% → 28.1% |
| T1 AI-Generated Feedback in Programming Education | 16 → 19 | 24.2% → 24.8% |
| T2 Developer Trust and Experience with AI Coding Assistants | 15 → 15 | 24.2% → 23.7% |
| T3 Empirical Code Correctness, Testing, and Non-Determinism | 13 → 14 | 22.5% → 23.4% |
| FT0 Programming Education: Instruction, Grading, and Trust | 17 → 17 | 26.6% → 25.7% |
| FT1 Code Repair, Verification, and Determinism Benchmarking | 8 → 9 | 13.5% → 13.9% |
| FT2 Practitioner Perspectives on Package Hallucination and Security Risk | 16 → 17 | 22.7% → 22.8% |
| FT3 Iterative and Retrieval-Based Hallucination Mitigation | 25 → 27 | 37.2% → 37.5% |

### 2.3 Projected topic distributions of the added studies

| Study | Metadata dominant (prob.) | Full-text dominant (prob.) | Frozen-vocabulary coverage, metadata / full text |
|---|---|---|---|
| S72 | T1 (0.405; T3 0.396) | FT1 (0.409) | 71/148 / 660/3,821 tokens |
| S73 | T1 (0.364) | FT3 (0.419) | 40/99 / 784/4,298 |
| S74 | T1 (0.559) | FT2 (0.493) | 68/236 / 354/1,590 |
| S75 | T3 (0.563) | FT3 (0.603) | 19/61 / 988/4,121 |

### 2.4 Cross-representation agreement (70 studies)

| | 66 (manuscript) | 70 (projected) |
|---|---:|---:|
| ARI / NMI | 0.238 / 0.274 | 0.200 / 0.247 |
| Permutation test (10,000, seed 42) | p ≈ 0.0001 | p(ARI) = p(NMI) = 0.0001 |
| T0 → FT3 concentration | 17/22 | 17/22 |
| T1 → FT0 | 9/16 | 9/19 |

---

## 3. Sensitivity analysis: full protocol re-run on 70 studies

### 3.1 Configuration re-selected by Stages 1–2

| | Metadata 66 | Metadata 70 | Full text 66 | Full text 70 |
|---|---|---|---|---|
| Preprocessing | HF-B, unigram | **HF-A**, unigram | HF-A, unigram | HF-A, unigram |
| Dictionary (no_below / no_above) | 6 / 0.40 | 6 / 0.40 | 6 / 0.40 | 6 / 0.40 |
| Vocabulary | 208 | 233 | 1,503 | 1,583 |
| Priors (α / η) | 1.0 / auto | 1.0 / auto | auto / auto | auto / auto |
| Training (passes / iterations) | 20 / 200 | 20 / 200 | 20 / 200 | 20 / 200 |

The only change concerns the metadata filler-word list. On 70 studies, removing it no longer
improves C_v by the pre-specified margin: the advantage is −0.017, against +0.024 on 66 studies
and a threshold of 0.02. The full-text configuration is identical to the frozen one.

### 3.2 Topic-number search and representative model (k=4)

| | Metadata 66 | Metadata 70 | Full text 66 | Full text 70 |
|---|---:|---:|---:|---:|
| Finalists after Pareto screening | {2,3,4,5} | {2,3,4,5} | {2,3,4,5} | {2,3,4,5} |
| Structural-medoid seed | 1212 | 909 | 505 | 1717 |
| Mean C_v (SD) | 0.358 (0.049) | 0.358 (0.033) | 0.296 (0.027) | 0.284 (0.019) |
| Mean C_NPMI (SD) | −0.164 (0.015) | −0.155 (0.019) | −0.251 (0.017) | −0.249 (0.019) |
| Cross-seed stability (SD) | 0.582 (0.051) | 0.582 (0.041) | 0.591 (0.030) | 0.589 (0.034) |
| Topic diversity (top-25) | 0.849 | 0.845 | 0.907 | 0.911 |
| Zero-dominance / thin topics | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

### 3.3 Correspondence with the manuscript topics

Re-run topics were matched to manuscript topics by Hungarian alignment on Jensen–Shannon
distance over the shared vocabulary (Figure S6).

| Manuscript topic | Re-run topic | JS similarity | Dominant studies 66 → 70 | Prevalence 66 → 70 | Re-run top terms |
|---|---|---:|---|---|---|
| T0 Hallucination benchmarks & mitigation | 3 | 0.762 | 22 → 23 | 29.2% → 27.7% | hallucination, prompt, api, engineering, propose, challenge, requirement |
| T1 Programming education feedback | 2 | 0.613 | 16 → 20 | 24.2% → 25.7% | problem, program, human, solution, test, ai, feedback, solve, quality |
| T2 Developer trust & experience | 0 | 0.780 | 15 → 20 | 24.2% → 28.1% | ai, tool, student, use, developer, assistant, participant, research |
| T3 Correctness, testing & non-determinism | 1 | 0.620 | 13 → 7 | 22.5% → 18.5% | class, level, development, empirical, scenario, different, benchmark |
| FT0 Programming education | 2 | 0.663 | 17 → 24 | 26.6% → 34.2% | course, assignment, education, participant, grade, bridge, refinement |
| FT1 Repair & verification | 3 | 0.564 | 8 → 17 | 13.5% → 26.5% | humaneval, similarity, exercise, predict, verification, repair, buggy |
| FT2 Package hallucination & security | 1 | 0.572 | 16 → 13 | 22.7% → 16.3% | participant, survey, trust, attack, mode, buggy, iteration |
| FT3 Iterative/retrieval mitigation | 0 | 0.557 | 25 → 16 | 37.2% → 23.0% | package, round, javascript, conflict, dependency, frequency, leetcode |

**Document assignments on the 66 common studies:**

| | Studies keeping their (aligned) topic | ARI / NMI | Reference: re-seeding the 66-study model alone, ARI median (range) |
|---|---|---|---|
| Metadata | 50/66 (75.8%) | 0.546 / 0.560 | 0.294 (0.034–0.566) |
| Full text | 33/66 (50.0%) | 0.150 / 0.249 | 0.207 (0.105–0.314) |

**Added studies in the re-run.**

- Metadata: S72 and S75 fall under the T1-like topic (0.94 and 0.81), S73 under the T0-like
  topic (0.48), and S74 under the T2-like topic (0.41).
- Full text: each added study is absorbed almost entirely by one topic (0.60–1.00). Its
  distinctive terms ("bridge", "refinement", "leetcode", "humaneval") enter that topic's top-term
  list. This illustrates the known sensitivity of full-text LDA to long, lexically distinctive
  documents.

### 3.4 Robustness (k=4)

| | Metadata 66 | Metadata 70 | Full text 66 | Full text 70 |
|---|---:|---:|---:|---:|
| 80% subsampling: JS, mean (SD) | 0.812 (0.032) | 0.791 (0.044) | 0.810 (0.038) | 0.814 (0.034) |
| 80% subsampling: ARI, mean (SD) | 0.806 (0.091) | 0.668 (0.110) | 0.799 (0.099) | 0.738 (0.101) |
| Training effort (100 passes / 2,000 iterations): ARI | 0.929 | 0.843 | 0.856 | 0.783 |
| Dictionary neighbours: JS | 0.552 / 0.517 | 0.578 / 0.577 | 0.569 / 0.516 | 0.508 / 0.484 |
| Dictionary neighbours: ARI | 0.236 / 0.152 | 0.306 / 0.415 | 0.284 / 0.230 | 0.088 / 0.181 |
| Length vs confidence, Pearson r (p) | — | — | 0.358 (0.003) | 0.280 (0.019) |
| Length-balanced model: JS / ARI / NMI | — | — | 0.938 / 0.945 / 0.936 | 0.933 / 0.849 / 0.852 |

### 3.5 Cross-representation comparison (re-run models)

| | 66 | 70 re-run |
|---|---:|---:|
| ARI / NMI | 0.238 / 0.274 | 0.066 / 0.130 |
| Permutation p(ARI) / p(NMI) | ≈ 0.0001 | 0.008 / 0.008 |
| Shared vocabulary | 19 terms | 21 terms |

### 3.6 Secondary check: refit with the frozen 66-study configuration

This check repeats Stages 3–7 on 70 studies without re-selecting the configuration. Its
full-text results are identical to §3.2–3.5. For the metadata:

| Measure | Value |
|---|---|
| Medoid seed | 1818 |
| Dominant counts | 16/27/16/11 |
| Topic similarity to the manuscript topics (JS) | 0.62–0.79 |
| Common studies keeping their topic | 44/66 (ARI 0.344) |
| Subsampling ARI | 0.551 |
| Cross-representation ARI | 0.079 (p = 0.003) |

Details: `../option3_projection_plus_refit/REPORT.md`.

---

## 4. Figures

All figures use the manuscript style (grayscale, serif, vector PDF plus 450 dpi PNG) and are
generated by `src/make_update70_figures.py` from saved result files.

### Main text (replace the manuscript versions)

| File | Replaces | Suggested caption |
|---|---|---|
| `figures/main/lda_workflow_70.pdf` | `lda_workflow.png` | Overview of the LDA analytical workflow. Panels 1–3 summarise corpus preparation, topic modelling and model selection, and robustness analysis and topic characterisation for the metadata and full-text representations of the 66 studies used for model fitting. Panel 4 summarises the treatment of the four studies added after the second-rater reconciliation: out-of-sample projection onto the frozen models (primary analysis) and a full re-run of the protocol on all 70 studies (sensitivity analysis). |
| `figures/main/model_selection_diagnostics.pdf` | unchanged (identical file) | Unchanged. The primary models were not refitted. |
| `figures/main/topic_prevalence_70.pdf` | `topic_prevalence.pdf` | Corpus-wide prevalence of the four topics in the primary metadata LDA model. Prevalence is the mean document–topic probability across all 70 primary studies: 66 studies from the fitted model and four added studies (S72–S75) assigned by out-of-sample inference. Topic membership is probabilistic rather than mutually exclusive. |
| `figures/main/topic_contingency_70.pdf` | `topic_contingency.pdf` | Cross-representation correspondence between dominant metadata and full-text topics across the 70 primary studies, with the four added studies assigned by out-of-sample inference. Agreement was modest (ARI=0.200, NMI=0.247) but exceeded that obtained under 10,000 randomly permuted assignments (p=0.0001). Concentrated correspondence remains visible for the hallucination/mitigation and education topics. |

### Supplementary

| File | Content / suggested caption |
|---|---|
| `S1_fulltext_topic_prevalence_70.pdf` | Corpus-wide prevalence of the four full-text topics across the 70 studies (S72–S75 projected). |
| `S2_robustness_summary.pdf` | Unchanged manuscript robustness figure (66-study models). |
| `S3_topic_contingency_rowpct_70.pdf` | The main contingency figure expressed as row percentages. |
| `S4_projected_new_studies.pdf` | Projected topic distributions of S72–S75 under the frozen metadata (A) and full-text (B) models. Labels give the dominant topic and its probability. |
| `S5a_option2_model_selection_metadata.pdf` / `S5b_..._fulltext.pdf` | Diagnostic profiles of the k=2–20 search in the full-protocol re-run on 70 studies, in the same layout as the manuscript figure. Finalists are k ∈ {2,3,4,5}. |
| `S6_option2_topic_alignment_66_vs_70.pdf` | Jensen–Shannon similarity between re-run topics (70 studies) and manuscript topics (66 studies). Outlined cells are the Hungarian-matched pairs. |
| `S7_option2_robustness_summary.pdf` | Robustness of the re-run k=4 solutions, in the same layout as Figure S2. |
| `S8_option2_topic_contingency.pdf` | Cross-representation contingency of the re-run models (ARI=0.066, NMI=0.130, p=0.008), with the aligned manuscript topic shown for each re-run topic. |

---

## 5. Suggested manuscript text

**Methods (end of the LDA corpus-preparation subsection).**

> The LDA models were fitted, selected and evaluated on the 66 primary studies included at the
> time of analysis, and their configuration, topic structure and human evaluation were frozen
> before the second-rater reconciliation. Four studies included as a result of that
> reconciliation (S72–S75) were assigned to the frozen metadata and full-text models by
> out-of-sample inference. Each study was prepared with the same extraction and preprocessing
> pipeline, represented with the frozen dictionary, and its topic distribution was inferred from
> the frozen model (20 inference draws; the dominant topic was identical across draws). To
> assess whether the topic structure depends on this choice, the complete pre-registered
> protocol (dictionary and preprocessing selection, prior and convergence selection,
> topic-number search, robustness analysis and cross-representation comparison) was re-run on
> all 70 studies as a sensitivity analysis.

**Results (after the metadata topic description).**

> When the four added studies were projected onto the frozen metadata model, three were assigned
> predominantly to T1 and one to T3. Their maximum topic probabilities (0.36–0.60) were lower
> than those of most original studies, indicating that these studies lie at the margins of the
> existing themes. Topic prevalence changed by at most 1.1 percentage points
> (Figure~\ref{fig:metadata_topic_prevalence}). In the full-protocol re-run on 70 studies, the
> same candidate set ($k\in\{2,3,4,5\}$) was retained for both representations, and the $k=4$
> metadata solution showed comparable coherence and cross-seed stability ($C_v=0.358$,
> stability $=0.582$). All four manuscript topics were recovered, with Jensen–Shannon similarity
> of 0.61–0.78 to the matched topics, and 50 of the 66 original studies (75.8\%) retained their
> dominant topic. This exceeds the agreement obtained by re-seeding the original model
> (median ARI 0.29). The full-text re-run reorganised more strongly (JS 0.56–0.66; 50\% of
> studies retained their topic), and cross-representation agreement declined (ARI$=0.066$,
> $p=0.008$), underscoring that full-text topics are more sensitive to corpus composition
> (Supplementary Figures S5–S8).

**Limitations (add one sentence).**

> The four studies added after the reconciliation were assigned to the existing topics by
> out-of-sample inference rather than contributing to model fitting; a full re-run of the
> protocol on all 70 studies reproduced the metadata themes but showed greater sensitivity of
> the full-text topics and of cross-representation agreement.

---

## 6. Provenance

- Primary analysis: `update_70/option1_projection/` (script `src/project_new_studies.py`).
  The per-study distributions for all 70 studies are in `doc_topics_70_*.csv`.
- Sensitivity analysis: `update_70/option2_full_protocol_70/`, a self-contained workspace with
  its own README. Stage 1 ran in parallel (`src/stage1_sweep_parallel.py`); on a 12-cell sample
  it reproduced the frozen serial 66-study results exactly.
- Secondary check: `update_70/option3_projection_plus_refit/sensitivity_refit_70/`.
- Extraction of the 66 original studies was re-run and reproduced the frozen texts byte for byte.
  Both frozen final models reproduce exactly.
- S75 was prepared from the author preprint (25 pages), not the Springer version of record.
  Title and abstract are the same.
- Human evaluation was not repeated. It still applies to the primary (66-study) models. Blinded
  packets for the re-run finalists are in `update_70/option2_full_protocol_70/human_validation_packets_70/`.
