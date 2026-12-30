# Adding S72–S75: comparison of the three options

| | Option 1: projection | Option 2: full protocol re-run on 70 | Option 3: projection + sensitivity refit |
|---|---|---|---|
| Folder | `option1_projection/` | `option2_full_protocol_70/` | `option3_projection_plus_refit/` |
| What is refitted | Nothing. S72–S75 are inferred on the frozen 66-study models | Everything: Stages 1–7 on 70 studies | Primary: nothing (= Option 1). Sensitivity: Stages 3–7 on 70 studies with the frozen 66-study configuration |
| Manuscript topics, labels and values | Unchanged | Replaced | Unchanged |
| Human evaluation | Still valid (66-study models) | Must be redone (packets ready) | Still valid for the primary result |
| Faithful to the pre-registered protocol on the final corpus | No (model built on 66) | **Yes** | Primary no; sensitivity partly (config not re-selected) |

## Key numbers

| | Manuscript (66) | Option 1 | Option 2 | Option 3 sensitivity (frozen-config refit) |
|---|---|---|---|---|
| **Metadata configuration** | HF-B, 6/0.40, α 1.0 | same (frozen) | **HF-A**, 6/0.40, α 1.0 | same as 66 |
| **Full-text configuration** | HF-A, 6/0.40, α auto | same (frozen) | same as 66 | same as 66 |
| Finalists (both representations) | {2,3,4,5} | — | {2,3,4,5} | {2,3,4,5} |
| Metadata dominant counts (k=4) | 22/16/15/13 | 22/19/15/14 | 20/7/20/23 | 16/27/16/11 |
| Full-text dominant counts (k=4) | 17/8/16/25 | 17/9/17/27 | 16/13/24/17 | 16/13/24/17 |
| Metadata C_v / stability | 0.358 / 0.582 | (unchanged) | 0.358 / 0.582 | 0.365 / 0.569 |
| Full-text C_v / stability | 0.296 / 0.591 | (unchanged) | 0.284 / 0.589 | 0.284 / 0.589 |
| Metadata: 66 common studies keeping their topic | — | 66/66 | **50/66 (ARI 0.546)** | 44/66 (ARI 0.344) |
| Full text: 66 common studies keeping their topic | — | 66/66 | 33/66 (ARI 0.150) | 33/66 (ARI 0.150) |
| Metadata topic similarity to manuscript (JS) | — | 1.00 | 0.61–0.78 | 0.62–0.79 |
| Full-text topic similarity to manuscript (JS) | — | 1.00 | 0.56–0.66 | 0.56–0.66 |
| Metadata subsampling ARI | 0.806 | (unchanged) | 0.668 | 0.551 |
| Full-text subsampling ARI | 0.799 | (unchanged) | 0.738 | 0.738 |
| Cross-representation ARI / NMI | 0.238 / 0.274 | 0.200 / 0.247 | 0.066 / 0.130 | 0.079 / 0.163 |
| Cross-representation permutation p | ≈ 0.0001 | 0.0001 | 0.008 | 0.003 |
| Confidence of S72–S75 assignment | — | low (0.36–0.60) | mixed (0.41–0.94) | high in full text (0.60–1.00) |

Reference: re-seeding alone on the same 66 studies moves document assignments by ARI median
0.29 (metadata) and 0.21 (full text).

## Reading

- **Option 1** keeps the manuscript intact. However, the four studies are classified with low
  confidence and some assignments fit poorly on meaning. On its own it leaves the obvious
  question unanswered: would refitting change the results?
- **Option 2** is the most rigorous refit, because it applies the full protocol to the final
  corpus. It re-selects one preprocessing decision (metadata HF-A instead of HF-B). Its metadata
  topics are the closest of the two refits to the manuscript: 76% of studies keep their topic,
  and T0 and T2 are strongly preserved. Its full-text results are the same as the frozen-config
  refit, and they reorganise more. Cross-representation agreement drops to ARI 0.066, although
  it is still above chance. Using it as the primary result means new labels, new human
  evaluation and rewriting the RQ5 results.
- **Option 3** keeps the manuscript intact and answers the refit question with a sensitivity
  analysis.

## Recommendation

**Option 3, with Option 2 as its sensitivity analysis** in place of the frozen-config refit:

1. The primary result stays the manuscript's 66-study models, labels and human evaluation. The
   four added studies are reported as projected onto them, with their confidence values.
2. The sensitivity analysis is the full protocol re-run on 70 studies (Option 2). The reason is
   methodological, not the fact that its numbers look better: it is the analysis the
   pre-registered protocol defines for a 70-study corpus. The frozen-config refit was a
   shortcut that skipped re-selecting the configuration. For full transparency, the
   frozen-config refit can still be listed in the supplement as a second sensitivity check.
3. What to report: the same candidate set k ∈ {2,3,4,5}; the same quality metrics; metadata
   themes preserved, with 76% of studies keeping their topic, which is above re-seeding
   variability; full-text topics and cross-representation agreement more sensitive. All of this
   matches the manuscript's existing caution that the topics describe corpus-level lexical
   structure and that document-level assignments are only moderately robust.

Choose **Option 2 as the primary analysis** only if the editor or a reviewer requires the LDA to
be fitted on the final 70-study corpus. In that case the blinded packets in
`option2_full_protocol_70/human_validation_packets_70/` have to be rated and the topics
relabelled before the RQ5 text can be rewritten.
