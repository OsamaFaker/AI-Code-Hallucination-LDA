# 66 vs 70 studies -- fulltext, k=4

- 66-study model: seed 505, refit reproduces frozen dominant counts [17, 8, 16, 25] exactly.
- 70-study model: configuration {'hf': 'A', 'bigrams': False, 'no_below': 6, 'no_above': 0.4, 'alpha': 'auto', 'eta': 'auto', 'passes': 20, 'iterations': 200}; structural-medoid seed 1717; vocabulary 1583 (66-study: 1503; shared 1500).

## Topic alignment (Hungarian on JS distance, shared vocabulary)

| 66-study topic | 70-study topic | JS similarity | top-10 Jaccard | dominant 66 -> 70 | prevalence 70 | 70-study top-10 terms |
|---|---|---|---|---|---|---|
| FT0 Programming Education: Instruction, Grading, and Trust | 2 | 0.6627 | 0.4286 | 17 -> 24 | 26.6% -> 34.2% | course, assignment, education, participant, grade, bridge, refinement, technical, instructor, idea |
| FT1 Code Repair, Verification, and Determinism Benchmarking | 3 | 0.5642 | 0.4286 | 8 -> 17 | 13.5% -> 26.5% | humaneval, similarity, exercise, predict, verification, repair, buggy, determinism, candidate, conversation |
| FT2 Practitioner Perspectives on Package Hallucination and Security Risk | 1 | 0.5719 | 0.25 | 16 -> 13 | 22.7% -> 16.3% | participant, survey, trust, attack, mode, buggy, iteration, exploration, chat, dialogue |
| FT3 Iterative and Retrieval-Based Hallucination Mitigation | 0 | 0.5573 | 0.1765 | 25 -> 16 | 37.2% -> 23.0% | package, round, javascript, conflict, dependency, frequency, leetcode, multi, memory, fixing |

Full JS-similarity matrix (rows: 70-study topics, columns: 66-study topics):

| | FT0 | FT1 | FT2 | FT3 |
|---|---|---|---|---|
| topic 0 | 0.320 | 0.470 | 0.502 | 0.557 |
| topic 1 | 0.534 | 0.354 | 0.572 | 0.362 |
| topic 2 | 0.663 | 0.349 | 0.468 | 0.430 |
| topic 3 | 0.330 | 0.564 | 0.411 | 0.570 |

## Document assignments on the 66 common studies

- ARI = 0.1503, NMI = 0.2487
- Same (aligned) dominant topic: 33/66 (50.0%); changed: 33
- Reference -- re-seeding alone on the same 66 studies (frozen model vs the other 19 definitive seeds): ARI median 0.2069, mean 0.2007, range 0.1046-0.3138
- Reference -- 70 studies fitted with the frozen 66-study seed (505) instead of the 70-study medoid: ARI 0.0852

Contingency (rows: 66-study topic, columns: 70-study topic):

| | 70-t0 (~FT3) | 70-t1 (~FT2) | 70-t2 (~FT0) | 70-t3 (~FT1) |
|---|---|---|---|---|
| FT0 | 0 | 4 | 13 | 0 |
| FT1 | 1 | 2 | 0 | 5 |
| FT2 | 4 | 6 | 4 | 2 |
| FT3 | 9 | 1 | 6 | 9 |

Studies whose aligned dominant topic changed: S01, S02, S05, S08, S11, S13, S18, S19, S20, S22, S25, S26, S28, S31, S32, S35, S44, S45, S46, S49, S50, S52, S53, S56, S57, S58, S59, S61, S62, S64, S65, S66, S71

## New studies

| Study | dominant 70-study topic (aligned 66 label) | max prob | topic distribution |
|---|---|---|---|
| S72 | 0 (FT3 Iterative and Retrieval-Based Hallucination Mitigation) | 0.987 | [0.987, 0.013, 0.0, 0.0] |
| S73 | 3 (FT1 Code Repair, Verification, and Determinism Benchmarking) | 1.000 | [0.0, 0.0, 0.0, 1.0] |
| S74 | 0 (FT3 Iterative and Retrieval-Based Hallucination Mitigation) | 0.603 | [0.603, 0.0, 0.147, 0.251] |
| S75 | 2 (FT0 Programming Education: Instruction, Grading, and Trust) | 1.000 | [0.0, 0.0, 1.0, 0.0] |
