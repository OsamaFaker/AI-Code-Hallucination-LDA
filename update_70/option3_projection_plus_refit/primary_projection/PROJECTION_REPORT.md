# Option A -- projection of S72-S75 onto the frozen 66-study models

The frozen 66-study models (metadata k=4 seed 1212; full text k=4 seed 505) were rebuilt, verified against the frozen dominant-study counts, and not refitted. The four added studies were preprocessed with the frozen pipeline and inferred with the frozen models (20 inference draws each; mean shown).

## metadata

| Study | tokens in frozen vocabulary | dominant topic | max prob | topic distribution (mean of draws) | stable across draws |
|---|---|---|---|---|---|
| S72 | 71/148 | T1 AI-Generated Feedback in Programming Education | 0.405 | [0.019, 0.405, 0.18, 0.396] | yes |
| S73 | 40/99 | T1 AI-Generated Feedback in Programming Education | 0.364 | [0.191, 0.364, 0.197, 0.248] | yes |
| S74 | 68/236 | T1 AI-Generated Feedback in Programming Education | 0.559 | [0.11, 0.559, 0.034, 0.296] | yes |
| S75 | 19/61 | T3 Empirical Code Correctness, Testing, and Non-Determinism | 0.563 | [0.079, 0.117, 0.241, 0.563] | yes |

| Topic | dominant studies 66 -> 70 | prevalence 66 -> 70 |
|---|---|---|
| T0 API/Code Hallucination: Benchmarks and Mitigation | 22 -> 22 | 29.2% -> 28.1% |
| T1 AI-Generated Feedback in Programming Education | 16 -> 19 | 24.2% -> 24.8% |
| T2 Developer Trust and Experience with AI Coding Assistants | 15 -> 15 | 24.2% -> 23.7% |
| T3 Empirical Code Correctness, Testing, and Non-Determinism | 13 -> 14 | 22.5% -> 23.4% |

## fulltext

| Study | tokens in frozen vocabulary | dominant topic | max prob | topic distribution (mean of draws) | stable across draws |
|---|---|---|---|---|---|
| S72 | 660/3821 | FT1 Code Repair, Verification, and Determinism Benchmarking | 0.409 | [0.132, 0.409, 0.094, 0.366] | yes |
| S73 | 784/4298 | FT3 Iterative and Retrieval-Based Hallucination Mitigation | 0.419 | [0.107, 0.339, 0.135, 0.419] | yes |
| S74 | 354/1590 | FT2 Practitioner Perspectives on Package Hallucination and Security Risk | 0.493 | [0.078, 0.096, 0.493, 0.333] | yes |
| S75 | 988/4121 | FT3 Iterative and Retrieval-Based Hallucination Mitigation | 0.603 | [0.139, 0.0, 0.258, 0.603] | yes |

| Topic | dominant studies 66 -> 70 | prevalence 66 -> 70 |
|---|---|---|
| FT0 Programming Education: Instruction, Grading, and Trust | 17 -> 17 | 26.6% -> 25.7% |
| FT1 Code Repair, Verification, and Determinism Benchmarking | 8 -> 9 | 13.5% -> 13.9% |
| FT2 Practitioner Perspectives on Package Hallucination and Security Risk | 16 -> 17 | 22.7% -> 22.8% |
| FT3 Iterative and Retrieval-Based Hallucination Mitigation | 25 -> 27 | 37.2% -> 37.5% |

## Cross-representation agreement (70 studies, projected)

- ARI = 0.1995, NMI = 0.2470 (66-study frozen: ARI 0.2384, NMI 0.2738)
- Permutation test (10000 permutations, seed 42): p(ARI) = 0.00010, p(NMI) = 0.00010

Contingency (rows: metadata T0-T3, columns: full text FT0-FT3):

| | FT0 | FT1 | FT2 | FT3 |
|---|---|---|---|---|
| T0 | 1 | 1 | 3 | 17 |
| T1 | 9 | 3 | 3 | 4 |
| T2 | 7 | 1 | 7 | 0 |
| T3 | 0 | 4 | 4 | 6 |
