# 66 vs 70 studies -- metadata, k=4

- 66-study model: seed 1212, refit reproduces frozen dominant counts [22, 16, 15, 13] exactly.
- 70-study model: structural-medoid seed 1818; vocabulary 225 (66-study: 208; shared 208).

## Topic alignment (Hungarian on JS distance, shared vocabulary)

| 66-study topic | 70-study topic | JS similarity | top-10 Jaccard | dominant 66 -> 70 | prevalence 70 | 70-study top-10 terms |
|---|---|---|---|---|---|---|
| T0 API/Code Hallucination: Benchmarks and Mitigation | 0 | 0.7859 | 0.4286 | 22 -> 16 | 29.2% -> 23.8% | hallucination, api, benchmark, class, propose, development, level, type, context, project |
| T1 AI-Generated Feedback in Programming Education | 3 | 0.6201 | 0.3333 | 16 -> 11 | 24.2% -> 17.7% | performance, learning, feedback, experiment, prompt, potential, framework, error, evaluation, strategy |
| T2 Developer Trust and Experience with AI Coding Assistants | 2 | 0.6892 | 0.5385 | 15 -> 16 | 24.2% -> 25.4% | ai, tool, student, use, assistant, copilot, developer, education, generative, design |
| T3 Empirical Code Correctness, Testing, and Non-Determinism | 1 | 0.7232 | 0.25 | 13 -> 27 | 22.5% -> 33.1% | problem, development, test, prompt, engineering, empirical, requirement, solution, program, user |

Full JS-similarity matrix (rows: 70-study topics, columns: 66-study topics):

| | T0 | T1 | T2 | T3 |
|---|---|---|---|---|
| topic 0 | 0.786 | 0.363 | 0.291 | 0.385 |
| topic 1 | 0.428 | 0.436 | 0.401 | 0.723 |
| topic 2 | 0.286 | 0.489 | 0.689 | 0.331 |
| topic 3 | 0.385 | 0.620 | 0.346 | 0.412 |

## Document assignments on the 66 common studies

- ARI = 0.3441, NMI = 0.4354
- Same (aligned) dominant topic: 44/66 (66.7%); changed: 22
- Reference -- re-seeding alone on the same 66 studies (frozen model vs the other 19 definitive seeds): ARI median 0.2935, mean 0.2956, range 0.0343-0.5657
- Reference -- 70 studies fitted with the frozen 66-study seed (1212) instead of the 70-study medoid: ARI 0.2887

Contingency (rows: 66-study topic, columns: 70-study topic):

| | 70-t0 (~T0) | 70-t1 (~T3) | 70-t2 (~T2) | 70-t3 (~T1) |
|---|---|---|---|---|
| T0 | 16 | 4 | 0 | 2 |
| T1 | 0 | 4 | 6 | 6 |
| T2 | 0 | 4 | 10 | 1 |
| T3 | 0 | 12 | 0 | 1 |

Studies whose aligned dominant topic changed: S02, S05, S07, S08, S10, S11, S12, S13, S15, S17, S19, S20, S31, S34, S35, S38, S39, S49, S56, S60, S63, S71

## New studies

| Study | dominant 70-study topic (aligned 66 label) | max prob | topic distribution |
|---|---|---|---|
| S72 | 1 (T3 Empirical Code Correctness, Testing, and Non-Determinism) | 0.600 | [0.029, 0.6, 0.348, 0.023] |
| S73 | 1 (T3 Empirical Code Correctness, Testing, and Non-Determinism) | 0.445 | [0.147, 0.445, 0.189, 0.22] |
| S74 | 3 (T1 AI-Generated Feedback in Programming Education) | 0.915 | [0.046, 0.025, 0.014, 0.915] |
| S75 | 1 (T3 Empirical Code Correctness, Testing, and Non-Determinism) | 0.856 | [0.039, 0.856, 0.058, 0.047] |
