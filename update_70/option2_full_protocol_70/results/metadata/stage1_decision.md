# Stage 1 Decision -- metadata

Per the frozen rules in PRE_EXECUTION_ANALYSIS_PLAN.md SS9.

## Per-variant best dictionary config (frozen selection rule)

| HF | bigrams | no_below | no_above | vocab | empty_docs | mean_cv | mean_stability | note |
|---|---|---|---|---|---|---|---|---|
| A | False | 6 | 0.4 | 233 | 0 | 0.3358 | 0.5103 | selected from 34 eligible configs at neighbour tolerance step=1 |
| A | True | 6 | 0.4 | 237 | 0 | 0.3164 | 0.5044 | selected from 40 eligible configs at neighbour tolerance step=1 |
| B | False | 6 | 0.4 | 225 | 0 | 0.3188 | 0.5090 | selected from 32 eligible configs at neighbour tolerance step=1 |
| B | True | 6 | 0.4 | 224 | 0 | 0.3468 | 0.5072 | selected from 34 eligible configs at neighbour tolerance step=1 |

## Step 1: unigram vs. bigram

- Bigram mean C_v advantage (averaged over HF-A/HF-B): 0.0043 (threshold: >0.02)
- Bigram stability loss: 0.0038 (threshold: <0.03)
- **Decision: unigram (default)**

## Step 2: HF-A vs. HF-B (at the chosen bigram setting)

- HF-B mean C_v advantage over HF-A: -0.0169 (threshold: >0.02)
- HF-B stability loss: 0.0013 (threshold: <0.03)
- **Decision: HF-A (retain domain terms)**

## FINAL Stage 1 configuration

- HF variant: **HF-A**
- Bigrams: **False**
- no_below: **6**
- no_above: **0.4**
- Vocabulary size: **233**
- Empty documents: **0**
- Pilot mean C_v: **0.3358** (SD 0.0310)
- Pilot mean C_NPMI: **-0.1814** (SD 0.0187)
- Pilot mean stability: **0.5103** (SD 0.0565)
- Pilot mean diversity: **0.5608**
- Selection note: selected from 34 eligible configs at neighbour tolerance step=1
