# Stage 4 Candidate Selection -- fulltext

## Mega-/thin-/zero-topic flags, all k (inspection triggers, not rejections)

| k | flags |
|---|---|
| 2 | large topic proportion: 60.0% |
| 3 | (none) |
| 4 | (none) |
| 5 | (none) |
| 6 | (none) |
| 7 | (none) |
| 8 | THIN (<5 studies) topics: 2 |
| 9 | THIN (<5 studies) topics: 2 |
| 10 | THIN (<5 studies) topics: 1 |
| 11 | THIN (<5 studies) topics: 2 |
| 12 | THIN (<5 studies) topics: 6 |
| 13 | THIN (<5 studies) topics: 7 |
| 14 | VERY THIN (<3 studies) topics: 1; THIN (<5 studies) topics: 9 |
| 15 | VERY THIN (<3 studies) topics: 1; THIN (<5 studies) topics: 10 |
| 16 | VERY THIN (<3 studies) topics: 2; THIN (<5 studies) topics: 12 |
| 17 | VERY THIN (<3 studies) topics: 3; THIN (<5 studies) topics: 11 |
| 18 | VERY THIN (<3 studies) topics: 2; THIN (<5 studies) topics: 14 |
| 19 | VERY THIN (<3 studies) topics: 3; THIN (<5 studies) topics: 13 |
| 20 | VERY THIN (<3 studies) topics: 5; THIN (<5 studies) topics: 15 |

## Pareto-optimal set: 19 k value(s)

k = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

## Finalists after frozen reduction rule (max 4, ranked by stability): 4 k value(s)

| k | mean_cv | mean_cnpmi | mean_stability | mean_diversity | redundancy_jaccard | zero_dom | thin<5 | entropy | assign_conf |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.2515 | -0.2716 | 0.7521 | 0.9870 | 0.0000 | 0 | 0 | 0.9709 | 0.8930 |
| 3 | 0.2736 | -0.2542 | 0.6420 | 0.9560 | 0.0000 | 0 | 0 | 0.9987 | 0.8756 |
| 4 | 0.2843 | -0.2487 | 0.5890 | 0.9105 | 0.0086 | 0 | 0 | 0.9816 | 0.7880 |
| 5 | 0.2984 | -0.2458 | 0.5495 | 0.8768 | 0.0317 | 0 | 0 | 0.9458 | 0.8244 |

## Cross-k persistence among finalists (rectangular Hungarian alignment)

| k1 | k2 | matched topics | mean JS similarity | mean top-20 Jaccard | unmatched in k2 |
|---|---|---|---|---|---|
| 2 | 3 | 2 | 0.7868 | 0.5147 | 1 |
| 3 | 4 | 3 | 0.6698 | 0.4828 | 1 |
| 4 | 5 | 4 | 0.6242 | 0.3626 | 1 |

High JS similarity / Jaccard between consecutive finalists suggests the larger k mostly subdivides or duplicates themes already present at the smaller k; low values suggest genuinely new themes emerge. Interpreted qualitatively in the final report, not used as an automatic elimination rule.
