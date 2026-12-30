# Lemmatization Audit -- Full text (Analysis B)

- Documents: 70
- Distinct surface forms (post-filter, pre-correction): 12489
- Distinct lemmas after correction: 9760
- Surface forms with raw (pre-correction) lemmatization inconsistency: 861

## Applied deterministic corrections (plan SS7)

Fixed overrides (spaCy lemmatizer errors / non-standard-usage normalization):

- `cod` -> `code`
- `datum` -> `data`

Plural-merge map, derived from this representation's own HF-A/unigram baseline vocabulary (lemma `X` -> `Xs` merged into `X` when both occur): **349 mappings**.

| plural | -> singular |
|---|---|
| abcdef_classes | abcdef_classe |
| actions | action |
| agents | agent |
| agreements | agreement |
| aids | aid |
| algorithms | algorithm |
| alternatives | alternative |
| amounts | amount |
| analytics | analytic |
| annotations | annotation |
| apirefs | apiref |
| apis | api |
| applications | application |
| apps | app |
| areas | area |
| arrays | array |
| assignments | assignment |
| assistants | assistant |
| assumptions | assumption |
| attacks | attack |
| attempts | attempt |
| attributes | attribute |
| authors | author |
| aws | aw |
| backgrounds | background |
| baselines | baseline |
| behaviors | behavior |
| benchmarks | benchmark |
| bins | bin |
| biostatistics | biostatistic |
| birds | bird |
| biswas | biswa |
| bugs | bug |
| candidates | candidate |
| cases | case |
| causes | cause |
| chains | chain |
| challenges | challenge |
| changes | change |
| characteristics | characteristic |
| chatbots | chatbot |
| chatgpts | chatgpt |
| cis | ci |
| cls | cl |
| cms | cm |
| codecontests | codecontest |
| codeforces | codeforce |
| codes | code |
| codewars | codewar |
| cohens | cohen |
| collections | collection |
| combinations | combination |
| commands | command |
| comments | comment |
| commits | commit |
| commons | common |
| comparisons | comparison |
| components | component |
| concepts | concept |
| conclusions | conclusion |
| conditions | condition |
| configs | config |
| configurations | configuration |
| conflicts | conflict |
| considerations | consideration |
| constraints | constraint |
| contexts | context |
| contributions | contribution |
| conventions | convention |
| courses | course |
| cross | cros |
| css | cs |
| cwes | cwe |
| cycles | cycle |
| datasets | dataset |
| declarations | declaration |
| definitions | definition |
| demographics | demographic |
| dependencies | dependencie |
| designs | design |
| details | detail |
| developers | developer |
| dfs | df |
| diagrams | diagram |
| directions | direction |
| dis | di |
| documents | document |
| domains | domain |
| dos | do |
| edges | edge |
| elements | element |
| emailutils | emailutil |
| endpoints | endpoint |
| ends | end |
| engineers | engineer |
| enumerations | enumeration |
| environments | environment |
| equals | equal |
| errors | error |
| ethics | ethic |
| examples | example |
| expectations | expectation |
| experiences | experience |
| experiments | experiment |
| experts | expert |
| explanations | explanation |
| expressions | expression |
| factors | factor |
| failures | failure |
| feathers | feather |
| features | feature |
| feeds | feed |
| fields | field |
| figs | fig |
| figures | figure |
| files | file |
| findings | finding |
| fis | fi |
| fms | fm |
| forms | form |
| fsms | fsm |
| funcs | func |
| functions | function |
| games | game |
| generates | generate |
| generations | generation |
| generators | generator |
| generics | generic |
| ghosts | ghost |
| giservices | giservice |
| gpt4hints | gpt4hint |
| gpus | gpu |
| graders | grader |
| grades | grade |
| graphics | graphic |
| groups | group |
| guidelines | guideline |
| hallucinations | hallucination |
| handles | handle |
| hendrycks | hendryck |
| heuristics | heuristic |
| hits | hit |
| holes | hole |
| https | http |
| humans | human |
| hyperparameters | hyperparameter |
| ides | ide |
| ids | id |
| impacts | impact |
| implications | implication |
| improvements | improvement |
| indicators | indicator |
| inputs | input |
| insertions | insertion |
| inspections | inspection |
| institutes | institute |
| instructors | instructor |
| interactions | interaction |
| interfaces | interface |
| invariants | invariant |
| involves | involve |
| ios | io |
| issues | issue |
| items | item |
| iterations | iteration |
| johns | john |
| judges | judge |
| katas | kata |
| keystrokes | keystroke |
| languages | language |
| lecturers | lecturer |
| lens | len |
| lessons | lesson |
| levels | level |
| librarians | librarian |
| limitations | limitation |
| lines | line |
| linters | linter |
| livestreams | livestream |
| llms | llm |
| lmms | lmm |
| lms | lm |
| locs | loc |
| logistics | logistic |
| logits | logit |
| logs | log |
| manybugs | manybug |
| mappings | mapping |
| mathematics | mathematic |
| means | mean |
| measures | measure |
| medians | median |
| messages | message |
| methods | method |
| metrics | metric |
| metricss | metrics |
| mis | mi |
| misinterpretations | misinterpretation |
| miss | mis |
| mistakes | mistake |
| mistakess | mistakes |
| mitigations | mitigation |
| models | model |
| modes | mode |
| names | name |
| negatives | negative |
| networks | network |
| news | new |
| nis | ni |
| num_less | num_les |
| numbers | number |
| objectives | objective |
| objects | object |
| obstacles | obstacle |
| occurrences | occurrence |
| operands | operand |
| operations | operation |
| opinions | opinion |
| optimizations | optimization |
| options | option |
| oss | os |
| outcomes | outcome |
| outputs | output |
| overlooks | overlook |
| packages | package |
| pages | page |
| pairs | pair |
| pandas | panda |
| papers | paper |
| parameters | parameter |
| params | param |
| participants | participant |
| pas | pa |
| pass | pas |
| patterns | pattern |
| perspectives | perspective |
| phrs | phr |
| plots | plot |
| pointers | pointer |
| points | point |
| poles | pole |
| positives | positive |
| practices | practice |
| practitioners | practitioner |
| presentations | presentation |
| problems | problem |
| programmers | programmer |
| projects | project |
| prompts | prompt |
| proofs | proof |
| publications | publication |
| questions | question |
| quixbugs | quixbug |
| rates | rate |
| recommendations | recommendation |
| remarks | remark |
| removes | remove |
| repositories | repositorie |
| requirements | requirement |
| res | re |
| researchers | researcher |
| resources | resource |
| respondents | respondent |
| responses | response |
| results | result |
| retrievals | retrieval |
| reviewers | reviewer |
| reviews | review |
| rnns | rnn |
| rqs | rq |
| rules | rule |
| sales | sale |
| samples | sample |
| scenarios | scenario |
| sciences | science |
| scores | score |
| seconds | second |
| sections | section |
| sects | sect |
| segments | segment |
| sequences | sequence |
| services | service |
| settings | setting |
| signatures | signature |
| sis | si |
| skills | skill |
| slides | slide |
| snippets | snippet |
| sns | sn |
| solutions | solution |
| sources | source |
| spaces | space |
| sstubs | sstub |
| stacks | stack |
| stakes | stake |
| standards | standard |
| starts | start |
| statements | statement |
| states | state |
| statistics | statistic |
| steps | step |
| streamers | streamer |
| strengths | strength |
| strings | string |
| structures | structure |
| students | student |
| subjects | subject |
| submissions | submission |
| suggestions | suggestion |
| sums | sum |
| supports | support |
| surveys | survey |
| systems | system |
| tables | table |
| tags | tag |
| tasks | task |
| techniques | technique |
| teos | teo |
| tests | test |
| themes | theme |
| thoughts | thought |
| threats | threat |
| times | time |
| tokens | token |
| tools | tool |
| topics | topic |
| traces | trace |
| transformers | transformer |
| treatments | treatment |
| trees | tree |
| trends | trend |
| trials | trial |
| ttbs | ttb |
| types | type |
| units | unit |
| urls | url |
| users | user |
| variables | variable |
| variants | variant |
| verbs | verb |
| vms | vm |
| walkthroughs | walkthrough |
| weights | weight |
| windows | window |
| works | work |
| workshops | workshop |
| xss | xs |
| years | year |
| zybooks | zybook |

## Raw (pre-correction) inconsistent lemmatization, for reference

| surface form | lemma : count |
|---|---|
| generated | generate:2013, generated:38 |
| llms | llms:1185, llm:419 |
| programming | programming:1387, program:35 |
| models | model:1036, models:53 |
| tasks | task:1013, tasks:25 |
| based | base:969, based:2 |
| data | datum:707, data:242 |
| participants | participant:913, participants:10 |
| results | result:906, results:2 |
| tools | tool:851, tools:38 |
| students | student:837, students:2 |
| coding | cod:643, coding:184 |
| problems | problem:726, problems:21 |
| cases | case:676, cases:23 |
| developers | developer:624, developers:2 |
| hallucinations | hallucination:558, hallucinations:37 |
| prompts | prompt:554, prompts:24 |
| tests | test:511, tests:20 |
| solutions | solution:454, solutions:14 |
| learning | learning:301, learn:146 |
| errors | error:433, errors:6 |
| generating | generate:408, generating:24 |
| questions | question:408, questions:21 |
| snippets | snippet:406, snippets:7 |
| types | type:371, types:15 |
| following | follow:270, following:108 |
| related | relate:299, related:72 |
| patterns | pattern:329, patterns:17 |
| languages | language:326, languages:8 |
| training | training:302, train:30 |
| users | user:318, users:1 |
| suggestions | suggestion:310, suggestions:7 |
| methods | method:299, methods:5 |
| issues | issue:282, issues:14 |
| understanding | understanding:194, understand:84 |
| testing | testing:240, test:36 |
| codes | code:266, codes:1 |
| scenarios | scenario:263, scenarios:2 |
| responses | response:260, responses:2 |
| findings | finding:248, findings:6 |

The plural-merge map above resolves the great majority of these (e.g. llms/llm, models/model, tools/tool). Remaining residual cases are genuine part-of-speech-dependent inflections (a word used as both noun and verb across different documents, or an irregular plural the +s suffix rule does not cover) rather than lemmatizer errors, and are left uncorrected.

## Top 60 terms by frequency, after correction (manual eyeball review)

| lemma | count |
|---|---|
| code | 9137 |
| generate | 3319 |
| chatgpt | 2904 |
| llm | 2516 |
| model | 2445 |
| prompt | 2088 |
| task | 1960 |
| generation | 1937 |
| test | 1837 |
| problem | 1462 |
| ai | 1418 |
| programming | 1387 |
| tool | 1372 |
| result | 1365 |
| al | 1317 |
| hallucination | 1309 |
| language | 1279 |
| study | 1271 |
| et | 1223 |
| participant | 1145 |
| provide | 1128 |
| student | 1123 |
| base | 1120 |
| case | 1106 |
| use | 1051 |
| user | 968 |
| example | 960 |
| solution | 959 |
| data | 950 |
| error | 851 |
| work | 846 |
| program | 845 |
| dataset | 843 |
| question | 836 |
| developer | 824 |
| api | 801 |
| method | 792 |
| different | 784 |
| time | 773 |
| software | 766 |
| function | 758 |
| performance | 739 |
| show | 729 |
| level | 724 |
| correct | 716 |
| type | 715 |
| output | 696 |
| include | 674 |
| process | 667 |
| number | 656 |
| high | 650 |
| table | 648 |
| copilot | 636 |
| human | 635 |
| python | 619 |
| figure | 607 |
| input | 604 |
| snippet | 598 |
| analysis | 583 |
| design | 575 |
