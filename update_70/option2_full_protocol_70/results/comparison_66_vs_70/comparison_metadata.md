# 66 vs 70 studies -- metadata, k=4

- 66-study model: seed 1212, refit reproduces frozen dominant counts [22, 16, 15, 13] exactly.
- 70-study model: configuration {'hf': 'A', 'bigrams': False, 'no_below': 6, 'no_above': 0.4, 'alpha': 1.0, 'eta': 'auto', 'passes': 20, 'iterations': 200}; structural-medoid seed 909; vocabulary 233 (66-study: 208; shared 208).

## Topic alignment (Hungarian on JS distance, shared vocabulary)

| 66-study topic | 70-study topic | JS similarity | top-10 Jaccard | dominant 66 -> 70 | prevalence 70 | 70-study top-10 terms |
|---|---|---|---|---|---|---|
| T0 API/Code Hallucination: Benchmarks and Mitigation | 3 | 0.7624 | 0.5385 | 22 -> 23 | 29.2% -> 27.7% | hallucination, prompt, api, engineering, propose, challenge, requirement, include, project, type |
| T1 AI-Generated Feedback in Programming Education | 2 | 0.6131 | 0.1765 | 16 -> 20 | 24.2% -> 25.7% | problem, program, human, solution, test, ai, feedback, solve, quality, user |
| T2 Developer Trust and Experience with AI Coding Assistants | 0 | 0.7795 | 0.8182 | 15 -> 20 | 24.2% -> 28.1% | ai, tool, student, use, developer, assistant, participant, research, development, experience |
| T3 Empirical Code Correctness, Testing, and Non-Determinism | 1 | 0.6199 | 0.1111 | 13 -> 7 | 22.5% -> 18.5% | class, level, development, empirical, scenario, different, process, multi, benchmark, perform |

Full JS-similarity matrix (rows: 70-study topics, columns: 66-study topics):

| | T0 | T1 | T2 | T3 |
|---|---|---|---|---|
| topic 0 | 0.300 | 0.451 | 0.779 | 0.347 |
| topic 1 | 0.430 | 0.381 | 0.303 | 0.620 |
| topic 2 | 0.336 | 0.613 | 0.349 | 0.510 |
| topic 3 | 0.762 | 0.393 | 0.299 | 0.376 |

## Document assignments on the 66 common studies

- ARI = 0.5457, NMI = 0.5597
- Same (aligned) dominant topic: 50/66 (75.8%); changed: 16
- Reference -- re-seeding alone on the same 66 studies (frozen model vs the other 19 definitive seeds): ARI median 0.2935, mean 0.2956, range 0.0343-0.5657
- Reference -- 70 studies fitted with the frozen 66-study seed (1212) instead of the 70-study medoid: ARI 0.2998

Contingency (rows: 66-study topic, columns: 70-study topic):

| | 70-t0 (~T2) | 70-t1 (~T3) | 70-t2 (~T1) | 70-t3 (~T0) |
|---|---|---|---|---|
| T0 | 0 | 2 | 0 | 20 |
| T1 | 4 | 0 | 11 | 1 |
| T2 | 14 | 0 | 1 | 0 |
| T3 | 1 | 5 | 6 | 1 |

Studies whose aligned dominant topic changed: S03, S12, S16, S21, S29, S30, S31, S32, S38, S41, S48, S53, S55, S59, S60, S64

## New studies

| Study | dominant 70-study topic (aligned 66 label) | max prob | topic distribution |
|---|---|---|---|
| S72 | 2 (T1 AI-Generated Feedback in Programming Education) | 0.944 | [0.024, 0.018, 0.944, 0.014] |
| S73 | 3 (T0 API/Code Hallucination: Benchmarks and Mitigation) | 0.476 | [0.208, 0.23, 0.087, 0.476] |
| S74 | 0 (T2 Developer Trust and Experience with AI Coding Assistants) | 0.413 | [0.413, 0.085, 0.405, 0.097] |
| S75 | 2 (T1 AI-Generated Feedback in Programming Education) | 0.812 | [0.055, 0.051, 0.812, 0.082] |
