# Lemmatization Audit -- Metadata (Analysis A)

- Documents: 70
- Distinct surface forms (post-filter, pre-correction): 2380
- Distinct lemmas after correction: 1865
- Surface forms with raw (pre-correction) lemmatization inconsistency: 93

## Applied deterministic corrections (plan SS7)

Fixed overrides (spaCy lemmatizer errors / non-standard-usage normalization):

- `cod` -> `code`
- `datum` -> `data`

Plural-merge map, derived from this representation's own HF-A/unigram baseline vocabulary (lemma `X` -> `Xs` merged into `X` when both occur): **35 mappings**.

| plural | -> singular |
|---|---|
| algorithms | algorithm |
| apis | api |
| applications | application |
| apps | app |
| assignments | assignment |
| challenges | challenge |
| chatbots | chatbot |
| commons | common |
| contexts | context |
| courses | course |
| engineers | engineer |
| examples | example |
| exercises | exercise |
| expectations | expectation |
| experiences | experience |
| explanations | explanation |
| factors | factor |
| hallucinations | hallucination |
| hands | hand |
| humans | human |
| instructors | instructor |
| interfaces | interface |
| issues | issue |
| languages | language |
| levels | level |
| llms | llm |
| models | model |
| outcomes | outcome |
| practices | practice |
| problems | problem |
| states | state |
| students | student |
| suggestions | suggestion |
| tasks | task |
| tools | tool |

## Raw (pre-correction) inconsistent lemmatization, for reference

| surface form | lemma : count |
|---|---|
| llms | llms:111, llm:38 |
| programming | programming:126, program:3 |
| models | model:82, models:36 |
| generated | generate:77, generated:3 |
| based | base:63, based:2 |
| hallucinations | hallucination:56, hallucinations:6 |
| tasks | task:47, tasks:1 |
| engineering | engineering:46, engineer:1 |
| students | student:44, students:2 |
| tools | tool:40, tools:4 |
| coding | cod:29, coding:7 |
| problems | problem:34, problems:1 |
| learning | learning:22, learn:10 |
| generating | generate:22, generating:3 |
| languages | language:20, languages:1 |
| data | datum:14, data:6 |
| challenges | challenge:15, challenges:3 |
| issues | issue:16, issues:1 |
| capabilities | capability:15, capabilities:1 |
| automated | automate:10, automated:4 |
| vulnerabilities | vulnerability:12, vulnerabilitie:1 |
| assignments | assignment:10, assignments:3 |
| testing | testing:9, test:3 |
| debugging | debugging:7, debug:4 |
| apis | api:10, apis:1 |
| experiences | experience:10, experiences:1 |
| solving | solve:9, solving:1 |
| promising | promising:8, promise:2 |
| grading | grade:6, grading:4 |
| uses | use:6, us:3 |
| analyzed | analyze:8, analyzed:1 |
| examples | example:7, examples:2 |
| proposed | propose:8, proposed:1 |
| applications | application:6, applications:1 |
| mitigating | mitigate:6, mitigating:1 |
| understanding | understand:4, understanding:3 |
| limited | limit:4, limited:3 |
| chatbots | chatbot:6, chatbots:1 |
| assisted | assist:6, assisted:1 |
| advanced | advanced:6, advance:1 |

The plural-merge map above resolves the great majority of these (e.g. llms/llm, models/model, tools/tool). Remaining residual cases are genuine part-of-speech-dependent inflections (a word used as both noun and verb across different documents, or an irregular plural the +s suffix rule does not cover) rather than lemmatizer errors, and are left uncorrected.

## Top 60 terms by frequency, after correction (manual eyeball review)

| lemma | count |
|---|---|
| code | 491 |
| llm | 224 |
| generation | 200 |
| chatgpt | 180 |
| model | 164 |
| language | 142 |
| generate | 142 |
| programming | 126 |
| large | 104 |
| hallucination | 104 |
| ai | 100 |
| study | 92 |
| software | 89 |
| tool | 67 |
| base | 66 |
| task | 62 |
| student | 57 |
| development | 56 |
| prompt | 52 |
| problem | 52 |
| result | 48 |
| engineering | 46 |
| provide | 44 |
| research | 40 |
| program | 38 |
| performance | 38 |
| work | 38 |
| paper | 37 |
| test | 37 |
| user | 36 |
| developer | 36 |
| demonstrate | 34 |
| use | 34 |
| human | 34 |
| api | 34 |
| potential | 33 |
| improve | 32 |
| process | 31 |
| solution | 31 |
| design | 30 |
| dataset | 30 |
| explore | 30 |
| evaluate | 30 |
| include | 30 |
| challenge | 29 |
| feedback | 29 |
| different | 29 |
| finding | 28 |
| propose | 28 |
| empirical | 27 |
| case | 26 |
| evaluation | 26 |
| class | 26 |
| issue | 26 |
| level | 25 |
| quality | 25 |
| experiment | 25 |
| education | 25 |
| method | 24 |
| gpt-4 | 24 |
