# Option 1: project the four added studies onto the frozen 66-study models

## What was done

After the second-rater reconciliation, four studies were added as primary studies:
B022 → S72, B038 → S73, B068 → S74 and B157 → S75. The 66-study LDA models reported in the
manuscript are kept **unchanged**: they are not refitted, re-tuned or re-selected. The four
added studies are classified post hoc by out-of-sample inference (fold-in) on those frozen
models.

1. The frozen final models were rebuilt from the 66-study corpus with the frozen configuration
   and seeds: metadata k=4 with seed 1212, and full text k=4 with seed 505. Each rebuilt model
   was checked against the frozen dominant-study counts and matched them exactly
   ([22, 16, 15, 13] and [17, 8, 16, 25]).
2. Each added study was prepared with the unchanged Stage-0 extraction code
   (`src/add_studies_70.py`) and with the frozen preprocessing. The plural-merge map is the
   frozen 66-study map, and both final configurations are unigram, so tokenization runs one
   document at a time. Each study was then turned into a bag of words with the frozen 66-study
   dictionary. Terms outside that dictionary are dropped, and how many were dropped is reported.
3. Topic distributions come from `LdaModel.get_document_topics`. Each study was inferred
   20 times, and the dominant topic was the same in every draw for all four studies.

Script: `src/project_new_studies.py`. Inputs: `update_70/corpus/`, plus the local, git-ignored
full texts `extraction/fulltext/S72..S75.txt`.

## Files

| File | Content |
|---|---|
| `PROJECTION_REPORT.md` | Topic distribution of each added study, topic counts and prevalence over 66 and over 70 studies, and cross-representation agreement over 70 studies |
| `projection_metadata.csv`, `projection_fulltext.csv` | Per-study projected distributions (mean and SD over the 20 draws), and token coverage by the frozen vocabulary |
| `projection_log.txt` | Console log of the run |

## Main results

| | Manuscript (66) | With projected S72–S75 (70) |
|---|---|---|
| Metadata dominant-study counts T0–T3 | 22 / 16 / 15 / 13 | 22 / 19 / 15 / 14 |
| Full-text dominant-study counts FT0–FT3 | 17 / 8 / 16 / 25 | 17 / 9 / 17 / 27 |
| Change in topic prevalence | — | at most 1.1 percentage points |
| Cross-representation ARI / NMI | 0.2384 / 0.2738 | 0.1995 / 0.2470 |
| Permutation test (10,000, seed 42) | p ≈ 0.0001 | p(ARI) = p(NMI) = 0.0001 |

| Study | Metadata (max prob) | Full text (max prob) |
|---|---|---|
| S72 Program Code Generation with Generative AIs | T1 (0.405; T3 0.396) | FT1 (0.409) |
| S73 Guiding ChatGPT for Better Code Generation | T1 (0.364) | FT3 (0.419) |
| S74 LLMs for Biostatistics and Coding in Radiology | T1 (0.559) | FT2 (0.493) |
| S75 AI-Assisted Programming with Test-Based Refinement | T3 (0.563) | FT3 (0.603) |

## Caveats to report

- The projected assignments have low confidence: the maximum probability is 0.36–0.60, while
  many of the 66 original studies exceed 0.8. Some assignments fit poorly on meaning. For
  example, S74 is assigned to FT2 and S72 to T1, where T3 is almost tied. The four studies do
  not fall clearly within any one of the 66-study themes.
- The frozen vocabulary covers only part of each added document. In the metadata it keeps
  19–71 of 61–236 tokens, and in the full text 354–988 of 1,590–4,298 tokens.
- The topic structure is still derived from 66 studies. The manuscript has to say this
  explicitly, for example: "The topic models were fitted on the 66 studies included at the time
  of analysis; the four studies added after the second-rater reconciliation were assigned to the
  existing topics by out-of-sample inference on the frozen models."
- S75 was prepared from the author preprint (25 pages) in `4 Primery study/`, not from the
  Springer version of record (27 pages). Title and abstract are the same; the full text differs
  slightly.
