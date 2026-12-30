# Stage 4 Candidate Selection -- metadata

## Mega-/thin-/zero-topic flags, all k (inspection triggers, not rejections)

| k | flags |
|---|---|
| 2 | large topic proportion: 50.0% |
| 3 | (none) |
| 4 | (none) |
| 5 | (none) |
| 6 | (none) |
| 7 | (none) |
| 8 | THIN (<5 studies) topics: 1 |
| 9 | THIN (<5 studies) topics: 2 |
| 10 | ZERO-DOMINANCE topics: 1; VERY THIN (<3 studies) topics: 1; THIN (<5 studies) topics: 4 |
| 11 | ZERO-DOMINANCE topics: 1; VERY THIN (<3 studies) topics: 1; THIN (<5 studies) topics: 4 |
| 12 | ZERO-DOMINANCE topics: 1; VERY THIN (<3 studies) topics: 2; THIN (<5 studies) topics: 4 |
| 13 | ZERO-DOMINANCE topics: 2; VERY THIN (<3 studies) topics: 3; THIN (<5 studies) topics: 6 |
| 14 | ZERO-DOMINANCE topics: 2; VERY THIN (<3 studies) topics: 4; THIN (<5 studies) topics: 7 |
| 15 | ZERO-DOMINANCE topics: 4; VERY THIN (<3 studies) topics: 6; THIN (<5 studies) topics: 8 |
| 16 | ZERO-DOMINANCE topics: 3; VERY THIN (<3 studies) topics: 7; THIN (<5 studies) topics: 9 |
| 17 | ZERO-DOMINANCE topics: 4; VERY THIN (<3 studies) topics: 8; THIN (<5 studies) topics: 10 |
| 18 | ZERO-DOMINANCE topics: 3; VERY THIN (<3 studies) topics: 6; THIN (<5 studies) topics: 14 |
| 19 | ZERO-DOMINANCE topics: 3; VERY THIN (<3 studies) topics: 7; THIN (<5 studies) topics: 14 |
| 20 | ZERO-DOMINANCE topics: 6; VERY THIN (<3 studies) topics: 12; THIN (<5 studies) topics: 15 |

## Pareto-optimal set: 16 k value(s)

k = [2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19]

## Finalists after frozen reduction rule (max 4, ranked by stability): 4 k value(s)

| k | mean_cv | mean_cnpmi | mean_stability | mean_diversity | redundancy_jaccard | zero_dom | thin<5 | entropy | assign_conf |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.3200 | -0.1439 | 0.7265 | 0.9370 | 0.0000 | 0 | 0 | 1.0000 | 0.8409 |
| 3 | 0.3659 | -0.1421 | 0.6428 | 0.8940 | 0.0716 | 0 | 0 | 0.9976 | 0.7592 |
| 4 | 0.3655 | -0.1550 | 0.5693 | 0.8410 | 0.0446 | 0 | 0 | 0.9615 | 0.6759 |
| 5 | 0.3666 | -0.1638 | 0.5351 | 0.8084 | 0.0314 | 0 | 0 | 0.9975 | 0.6143 |

## Cross-k persistence among finalists (rectangular Hungarian alignment)

| k1 | k2 | matched topics | mean JS similarity | mean top-20 Jaccard | unmatched in k2 |
|---|---|---|---|---|---|
| 2 | 3 | 2 | 0.7543 | 0.5692 | 1 |
| 3 | 4 | 3 | 0.7677 | 0.5018 | 1 |
| 4 | 5 | 4 | 0.8027 | 0.5963 | 1 |

High JS similarity / Jaccard between consecutive finalists suggests the larger k mostly subdivides or duplicates themes already present at the smaller k; low values suggest genuinely new themes emerge. Interpreted qualitatively in the final report, not used as an automatic elimination rule.
