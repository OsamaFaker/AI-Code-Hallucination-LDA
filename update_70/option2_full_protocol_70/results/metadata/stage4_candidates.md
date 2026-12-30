# Stage 4 Candidate Selection -- metadata

## Mega-/thin-/zero-topic flags, all k (inspection triggers, not rejections)

| k | flags |
|---|---|
| 2 | large topic proportion: 57.1% |
| 3 | (none) |
| 4 | (none) |
| 5 | (none) |
| 6 | (none) |
| 7 | (none) |
| 8 | VERY THIN (<3 studies) topics: 1; THIN (<5 studies) topics: 1 |
| 9 | ZERO-DOMINANCE topics: 1; VERY THIN (<3 studies) topics: 1; THIN (<5 studies) topics: 2 |
| 10 | ZERO-DOMINANCE topics: 1; VERY THIN (<3 studies) topics: 1; THIN (<5 studies) topics: 2 |
| 11 | ZERO-DOMINANCE topics: 1; VERY THIN (<3 studies) topics: 3; THIN (<5 studies) topics: 4 |
| 12 | ZERO-DOMINANCE topics: 1; VERY THIN (<3 studies) topics: 2; THIN (<5 studies) topics: 5 |
| 13 | ZERO-DOMINANCE topics: 1; VERY THIN (<3 studies) topics: 3; THIN (<5 studies) topics: 7 |
| 14 | ZERO-DOMINANCE topics: 4; VERY THIN (<3 studies) topics: 5; THIN (<5 studies) topics: 5 |
| 15 | ZERO-DOMINANCE topics: 5; VERY THIN (<3 studies) topics: 6; THIN (<5 studies) topics: 6 |
| 16 | ZERO-DOMINANCE topics: 5; VERY THIN (<3 studies) topics: 6; THIN (<5 studies) topics: 9 |
| 17 | ZERO-DOMINANCE topics: 5; VERY THIN (<3 studies) topics: 7; THIN (<5 studies) topics: 9 |
| 18 | ZERO-DOMINANCE topics: 5; VERY THIN (<3 studies) topics: 8; THIN (<5 studies) topics: 9 |
| 19 | ZERO-DOMINANCE topics: 5; VERY THIN (<3 studies) topics: 9; THIN (<5 studies) topics: 10 |
| 20 | ZERO-DOMINANCE topics: 6; VERY THIN (<3 studies) topics: 10; THIN (<5 studies) topics: 13 |

## Pareto-optimal set: 19 k value(s)

k = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

## Finalists after frozen reduction rule (max 4, ranked by stability): 4 k value(s)

| k | mean_cv | mean_cnpmi | mean_stability | mean_diversity | redundancy_jaccard | zero_dom | thin<5 | entropy | assign_conf |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.2863 | -0.1506 | 0.7081 | 0.9300 | 0.0526 | 0 | 0 | 0.9852 | 0.8495 |
| 3 | 0.3333 | -0.1442 | 0.6310 | 0.8767 | 0.0436 | 0 | 0 | 0.9976 | 0.7664 |
| 4 | 0.3581 | -0.1552 | 0.5817 | 0.8450 | 0.0349 | 0 | 0 | 0.9463 | 0.6999 |
| 5 | 0.3632 | -0.1598 | 0.5453 | 0.7972 | 0.0600 | 0 | 0 | 0.9726 | 0.6359 |

## Cross-k persistence among finalists (rectangular Hungarian alignment)

| k1 | k2 | matched topics | mean JS similarity | mean top-20 Jaccard | unmatched in k2 |
|---|---|---|---|---|---|
| 2 | 3 | 2 | 0.7749 | 0.51 | 1 |
| 3 | 4 | 3 | 0.7933 | 0.6127 | 1 |
| 4 | 5 | 4 | 0.6725 | 0.4883 | 1 |

High JS similarity / Jaccard between consecutive finalists suggests the larger k mostly subdivides or duplicates themes already present at the smaller k; low values suggest genuinely new themes emerge. Interpreted qualitatively in the final report, not used as an automatic elimination rule.
