# Option 2: full protocol re-run on 70 studies

The complete pre-registered pipeline was re-run on the 70-study corpus (66 + S72–S75) as if
the 70 studies had been the corpus from the start. Stage 0 audits, Stage 1 (preprocessing and
dictionary selection), Stage 2 (priors and convergence), Stage 3 (k = 2..20 with 20 seeds),
Stage 4 (Pareto screening), Stage 5 (robustness and length sensitivity), Stage 6
(interpretation and blinded packets) and Stage 7 (cross-representation comparison) were all
run with the frozen rules and grids. No setting was carried over from the 66-study analysis.

Stage 1 ran in parallel with `src/stage1_sweep_parallel.py`: the same cells and computation,
spread over worker processes. Before the run, a sample of 12 cells was recomputed on the
66-study corpus and matched the frozen serial results exactly, in every column except
wall-clock time.

This folder is a self-contained workspace. Every script resolves paths relative to this folder,
so `python src/<stage>.py` run from here reproduces it. It needs the 70 local full texts in
`extraction/fulltext/`, which are git-ignored and not redistributed.

## Configuration selected on 70 studies

| | Metadata 66 (manuscript) | Metadata 70 | Full text 66 (manuscript) | Full text 70 |
|---|---|---|---|---|
| Preprocessing | HF-B, unigram | **HF-A**, unigram | HF-A, unigram | HF-A, unigram |
| Dictionary | no_below 6, no_above 0.40 | same | no_below 6, no_above 0.40 | same |
| Vocabulary | 208 | 233 | 1,503 | 1,583 |
| Priors | alpha 1.0, eta auto | same | alpha auto, eta auto | same |
| Training | 20 passes / 200 iterations | same | 20 / 200 | same |

The only change is the metadata HF-A vs HF-B decision. On 70 studies, removing the
academic-filler list no longer improves C_v by more than the frozen 0.02 threshold: the
advantage is −0.017, against +0.024 on 66 studies. Because the full-text configuration equals
the frozen one, every full-text result here (Stages 3–5 and the packets) is identical to the
Option 3 sensitivity refit. This was checked file by file.

## Results (k=4)

| | Metadata 66 | Metadata 70 | Full text 66 | Full text 70 |
|---|---:|---:|---:|---:|
| Finalists | {2,3,4,5} | {2,3,4,5} | {2,3,4,5} | {2,3,4,5} |
| Structural-medoid seed | 1212 | 909 | 505 | 1717 |
| Mean C_v (SD) | 0.3584 (0.0485) | 0.3581 (0.0327) | 0.2957 (0.0271) | 0.2843 (0.0195) |
| Mean C_NPMI (SD) | −0.1638 (0.0146) | −0.1552 (0.0193) | −0.2512 (0.0166) | −0.2487 (0.0194) |
| Cross-seed stability (SD) | 0.5815 (0.0513) | 0.5817 (0.0412) | 0.5913 (0.0296) | 0.5890 (0.0336) |
| Topic diversity | 0.8490 | 0.8450 | 0.9070 | 0.9105 |
| Dominant-study counts | 22/16/15/13 | 20/7/20/23 | 17/8/16/25 | 16/13/24/17 |
| Subsampling JS / ARI | 0.812 / 0.806 | 0.791 / 0.668 | 0.810 / 0.799 | 0.814 / 0.738 |
| Training-effort ARI | 0.929 | 0.843 | 0.856 | 0.783 |
| Dictionary-neighbour ARI | 0.236 / 0.152 | 0.306 / 0.415 | 0.284 / 0.230 | 0.088 / 0.181 |

### Correspondence with the manuscript topics (`results/comparison_66_vs_70/`)

Metadata: the topics were aligned to the manuscript topics, and 50 of the 66 common studies
(75.8%) keep their aligned dominant topic (ARI 0.546, NMI 0.560). This is above the range seen
from re-seeding the 66-study model alone (median 0.294, range 0.034–0.566).

| Manuscript topic | JS similarity | Top-10 Jaccard | Dominant studies 66 → 70 | 70-study top terms |
|---|---:|---:|---|---|
| T0 API/Code Hallucination | 0.762 | 0.54 | 22 → 23 | hallucination, prompt, api, engineering, propose, challenge, requirement |
| T1 AI-Generated Feedback in Programming Education | 0.613 | 0.18 | 16 → 20 | problem, program, human, solution, test, ai, feedback, solve, quality |
| T2 Developer Trust and Experience | 0.780 | 0.82 | 15 → 20 | ai, tool, student, use, developer, assistant, participant, research |
| T3 Empirical Code Correctness and Testing | 0.620 | 0.11 | 13 → 7 | class, level, development, empirical, scenario, different, benchmark |

The added studies fall as follows: S72 and S75 go to the T1-like topic (0.94 and 0.81), S73 to
the T0-like topic (0.48), and S74 to the T2-like topic (0.41).

Full text: the result is identical to the Option 3 refit. Matched JS similarity is 0.557–0.663,
and 33 of 66 studies keep their aligned dominant topic (ARI 0.150).

### Cross-representation (Stage 7)

| | 66 | 70, Option 2 |
|---|---:|---:|
| ARI / NMI | 0.2384 / 0.2738 | 0.0660 / 0.1299 |
| Permutation p(ARI) / p(NMI) | ≈ 0.0001 | 0.0078 / 0.0081 |

## Not done here

- Human semantic evaluation. The protocol uses it, together with the quantitative criteria, to
  choose among the finalists {2,3,4,5}. k=4 is used here only provisionally, for comparability.
  Adopting this option needs the blinded packets in `human_validation_packets_70/` to be rated,
  and needs the topics to be relabelled. Do not give raters the ANSWER_KEY files.
- New topic labels. The full-text topics in particular have changed.
