"""
70-study update, Option 2 (full protocol re-run) -- compare the frozen 66-study
final models (frozen 66-study configuration) with the 70-study final models
(configuration re-selected by Stages 1-2 on 70 studies), k=4 per representation.

1. Rebuilds the frozen 66-study models from the first 66 studies only
   (deterministic refit with the frozen seeds 1212 / 505) and asserts that the
   frozen dominant-study counts are reproduced exactly.
2. Fits the 70-study models (structural-medoid seed from the 70-study Stage 3).
3. Aligns 70-study topics to 66-study topics (Hungarian matching on JS
   distance over the shared vocabulary, renormalised), and compares document
   assignments on the 66 common studies (ARI / NMI / contingency).
4. Reports dominant topic and full topic distribution of the 4 new studies.

Writes results/comparison_66_vs_70/comparison_{representation}.md and .csv files.
No selection decision is made here.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np
from gensim.corpora import Dictionary
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import jensenshannon
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

sys.path.insert(0, str(Path(__file__).parent))
from preprocessing import preprocess_variant, get_plural_merge_map
from lda_utils import fit_lda, topic_word_matrix
from stage1_select import load_sweep, decide_variant
from stage1_sweep import load_metadata_texts, load_fulltext_texts
from stage2_select import select_convergence, select_priors

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "results" / "comparison_66_vs_70"
NEW_IDS = ["S72", "S73", "S74", "S75"]
K = 4

FROZEN_66 = {
    "metadata": {"seed": 1212, "counts": [22, 16, 15, 13],
                 "labels": ["T0 API/Code Hallucination: Benchmarks and Mitigation",
                            "T1 AI-Generated Feedback in Programming Education",
                            "T2 Developer Trust and Experience with AI Coding Assistants",
                            "T3 Empirical Code Correctness, Testing, and Non-Determinism"]},
    "fulltext": {"seed": 505, "counts": [17, 8, 16, 25],
                 "labels": ["FT0 Programming Education: Instruction, Grading, and Trust",
                            "FT1 Code Repair, Verification, and Determinism Benchmarking",
                            "FT2 Practitioner Perspectives on Package Hallucination and Security Risk",
                            "FT3 Iterative and Retrieval-Based Hallucination Mitigation"]},
}


def medoid_seed_70(representation: str) -> int:
    with open(ROOT / "results" / representation / "k_sweep_summary.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if int(r["k"]) == K:
                return int(r["medoid_seed"])
    raise RuntimeError("k=4 row missing")


_TOKEN_CACHE: dict = {}


# Option 2 (full protocol re-run): the 66-study models are always rebuilt with
# the FROZEN 66-study configuration; the 70-study models use the configuration
# re-selected by this workspace's own Stage 1-2 on 70 studies.
FROZEN_66_CONFIG = {
    "metadata": {"hf": "B", "bigrams": False, "no_below": 6, "no_above": 0.4,
                 "alpha": 1.0, "eta": "auto", "passes": 20, "iterations": 200},
    "fulltext": {"hf": "A", "bigrams": False, "no_below": 6, "no_above": 0.4,
                 "alpha": "auto", "eta": "auto", "passes": 20, "iterations": 200},
}


def config_70(representation: str) -> dict:
    d1 = decide_variant(representation, load_sweep(representation))
    fc, priors, conv = d1["final_config"], select_priors(representation), select_convergence(representation)
    return {"hf": d1["chosen_hf"], "bigrams": d1["use_bigrams"], "no_below": fc["no_below"],
            "no_above": fc["no_above"], "alpha": priors["alpha"], "eta": priors["eta"],
            "passes": conv["passes"], "iterations": conv["iterations"]}


def fit(representation: str, ids: list[str], texts: list[str], seed: int, cfg: dict) -> dict:
    key = (representation, tuple(ids), cfg["hf"], cfg["bigrams"])
    if key not in _TOKEN_CACHE:  # spaCy preprocessing is deterministic; run it once per text set
        plural_map = get_plural_merge_map(texts)
        _TOKEN_CACHE[key] = preprocess_variant(texts, cfg["hf"], cfg["bigrams"], plural_map)
    tokens = _TOKEN_CACHE[key]
    dictionary = Dictionary(tokens)
    dictionary.filter_extremes(no_below=cfg["no_below"], no_above=cfg["no_above"])
    corpus = [dictionary.doc2bow(t) for t in tokens]
    model = fit_lda(corpus, dictionary, num_topics=K, seed=seed, passes=cfg["passes"],
                    iterations=cfg["iterations"], alpha=cfg["alpha"], eta=cfg["eta"])
    dt = np.zeros((len(ids), K))
    for i, bow in enumerate(corpus):
        for t, p in model.get_document_topics(bow, minimum_probability=0.0):
            dt[i, t] = p
    mat = topic_word_matrix(model)
    top = [[dictionary[j] for j in np.argsort(-row)[:15]] for row in mat]
    return {"ids": ids, "dictionary": dictionary, "matrix": mat, "doc_topic": dt,
            "dominant": dt.argmax(axis=1), "top_terms": top}


DEFINITIVE_SEEDS = [42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
                    1010, 1111, 1212, 1313, 1414, 1515, 1616, 1717, 1818, 1919]


def reseed_benchmark(representation: str, ids: list[str], texts: list[str], ref_dominant) -> list[float]:
    """ARI between the frozen 66-study model's dominant assignments and each of
    the other 19 definitive seeds fitted on the SAME 66 studies -- i.e. how much
    document assignments move from re-seeding alone, with no data change."""
    out = []
    for s in DEFINITIVE_SEEDS:
        if s == FROZEN_66[representation]["seed"]:
            continue
        out.append(adjusted_rand_score(ref_dominant, fit(representation, ids, texts, s, FROZEN_66_CONFIG[representation])["dominant"]))
    return out


def align(m66: dict, m70: dict):
    shared = sorted(set(m66["dictionary"].token2id) & set(m70["dictionary"].token2id))
    idx66 = [m66["dictionary"].token2id[t] for t in shared]
    idx70 = [m70["dictionary"].token2id[t] for t in shared]
    a = m66["matrix"][:, idx66]
    b = m70["matrix"][:, idx70]
    a = a / a.sum(axis=1, keepdims=True)
    b = b / b.sum(axis=1, keepdims=True)
    cost = np.nan_to_num(np.array([[jensenshannon(b[i], a[j], base=2) for j in range(K)]
                                   for i in range(K)]), nan=0.0)
    rows, cols = linear_sum_assignment(cost)  # rows: 70-topics, cols: 66-topics
    pairs = []
    for i, j in zip(rows, cols):
        t70 = set(m70["top_terms"][i][:10])
        t66 = set(m66["top_terms"][j][:10])
        pairs.append({"topic_70": int(i), "topic_66": int(j), "js_similarity": round(1 - cost[i, j], 4),
                      "top10_jaccard": round(len(t70 & t66) / len(t70 | t66), 4)})
    return pairs, len(shared), cost


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for rep in sys.argv[1:] or ["metadata", "fulltext"]:
        ids70, texts70 = load_metadata_texts() if rep == "metadata" else load_fulltext_texts()
        assert len(ids70) == 70 and ids70[-4:] == NEW_IDS
        keep = [i for i, s in enumerate(ids70) if s not in NEW_IDS]
        ids66 = [ids70[i] for i in keep]
        texts66 = [texts70[i] for i in keep]

        cfg70 = config_70(rep)
        m66 = fit(rep, ids66, texts66, FROZEN_66[rep]["seed"], FROZEN_66_CONFIG[rep])
        counts66 = [int((m66["dominant"] == t).sum()) for t in range(K)]
        assert counts66 == FROZEN_66[rep]["counts"], f"{rep}: 66-study refit {counts66} != frozen"
        seed70 = medoid_seed_70(rep)
        m70 = fit(rep, ids70, texts70, seed70, cfg70)
        counts70 = [int((m70["dominant"] == t).sum()) for t in range(K)]

        pairs, n_shared, cost = align(m66, m70)
        map70to66 = {p["topic_70"]: p["topic_66"] for p in pairs}
        labels66 = FROZEN_66[rep]["labels"]
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        with open(OUT_DIR / f"js_similarity_matrix_{rep}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)  # rows: 70-study topics; columns: 66-study topics
            w.writerow(["topic_70"] + [l.split()[0] for l in labels66])
            for i in range(K):
                w.writerow([i] + [round(float(1 - cost[i, j]), 4) for j in range(K)])
        with open(OUT_DIR / f"top_terms_70_{rep}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["topic_70", "aligned_66_topic", "top_15_terms"])
            for i in range(K):
                w.writerow([i, labels66[map70to66[i]].split()[0], ", ".join(m70["top_terms"][i])])

        dom70_on66 = m70["dominant"][keep]
        dom70_mapped = np.array([map70to66[t] for t in dom70_on66])
        ari = adjusted_rand_score(m66["dominant"], dom70_on66)
        nmi = normalized_mutual_info_score(m66["dominant"], dom70_on66)
        same = int((dom70_mapped == m66["dominant"]).sum())
        cont = np.zeros((K, K), dtype=int)
        for a, b in zip(m66["dominant"], dom70_on66):
            cont[a, b] += 1
        prev70 = m70["doc_topic"].mean(axis=0)
        bench = np.array(reseed_benchmark(rep, ids66, texts66, m66["dominant"]))
        # same 70-study data, but the frozen 66-study seed: separates the data effect from the seed change
        m70_same_seed = fit(rep, ids70, texts70, FROZEN_66[rep]["seed"], cfg70)
        ari_same_seed = adjusted_rand_score(m66["dominant"], m70_same_seed["dominant"][keep])

        with open(OUT_DIR / f"topic_alignment_{rep}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(pairs[0].keys()) + ["label_66", "dominant_70", "prevalence_70"])
            w.writeheader()
            for p in sorted(pairs, key=lambda x: x["topic_66"]):
                w.writerow({**p, "label_66": labels66[p["topic_66"]],
                            "dominant_70": counts70[p["topic_70"]],
                            "prevalence_70": round(float(prev70[p["topic_70"]]), 4)})
        with open(OUT_DIR / f"document_assignments_{rep}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Study_ID", "dominant_66", "dominant_70", "dominant_70_aligned_to_66", "changed",
                        "max_prob_70"] + [f"p70_topic{t}" for t in range(K)])
            d66 = dict(zip(ids66, m66["dominant"]))
            for i, sid in enumerate(ids70):
                t70 = int(m70["dominant"][i])
                o = d66.get(sid)
                w.writerow([sid, "" if o is None else int(o), t70, map70to66[t70],
                            "" if o is None else int(map70to66[t70] != o),
                            round(float(m70["doc_topic"][i].max()), 4)]
                           + [round(float(x), 4) for x in m70["doc_topic"][i]])

        md = OUT_DIR / f"comparison_{rep}.md"
        with open(md, "w", encoding="utf-8") as f:
            f.write(f"# 66 vs 70 studies -- {rep}, k={K}\n\n")
            f.write(f"- 66-study model: seed {FROZEN_66[rep]['seed']}, refit reproduces frozen dominant "
                    f"counts {counts66} exactly.\n")
            f.write(f"- 70-study model: configuration {cfg70}; structural-medoid seed {seed70}; vocabulary "
                    f"{len(m70['dictionary'])} (66-study: {len(m66['dictionary'])}; shared {n_shared}).\n\n")
            f.write("## Topic alignment (Hungarian on JS distance, shared vocabulary)\n\n")
            f.write("| 66-study topic | 70-study topic | JS similarity | top-10 Jaccard | dominant 66 -> 70 | "
                    "prevalence 70 | 70-study top-10 terms |\n|---|---|---|---|---|---|---|\n")
            prev66 = m66["doc_topic"].mean(axis=0)
            for p in sorted(pairs, key=lambda x: x["topic_66"]):
                j, i = p["topic_66"], p["topic_70"]
                f.write(f"| {labels66[j]} | {i} | {p['js_similarity']} | {p['top10_jaccard']} | "
                        f"{counts66[j]} -> {counts70[i]} | {prev66[j]:.1%} -> {prev70[i]:.1%} | "
                        f"{', '.join(m70['top_terms'][i][:10])} |\n")
            f.write("\nFull JS-similarity matrix (rows: 70-study topics, columns: 66-study topics):\n\n")
            f.write("| | " + " | ".join(l.split()[0] for l in labels66) + " |\n|---|" + "---|" * K + "\n")
            for i in range(K):
                f.write(f"| topic {i} | " + " | ".join(f"{1 - cost[i, j]:.3f}" for j in range(K)) + " |\n")
            f.write(f"\n## Document assignments on the 66 common studies\n\n")
            f.write(f"- ARI = {ari:.4f}, NMI = {nmi:.4f}\n")
            f.write(f"- Same (aligned) dominant topic: {same}/66 ({same / 66:.1%}); changed: {66 - same}\n")
            f.write(f"- Reference -- re-seeding alone on the same 66 studies (frozen model vs the other 19 "
                    f"definitive seeds): ARI median {np.median(bench):.4f}, mean {bench.mean():.4f}, "
                    f"range {bench.min():.4f}-{bench.max():.4f}\n")
            f.write(f"- Reference -- 70 studies fitted with the frozen 66-study seed "
                    f"({FROZEN_66[rep]['seed']}) instead of the 70-study medoid: ARI {ari_same_seed:.4f}\n\n")
            f.write("Contingency (rows: 66-study topic, columns: 70-study topic):\n\n")
            f.write("| | " + " | ".join(f"70-t{t} (~{labels66[map70to66[t]].split()[0]})" for t in range(K))
                    + " |\n|---|" + "---|" * K + "\n")
            for j in range(K):
                f.write(f"| {labels66[j].split()[0]} | " + " | ".join(str(x) for x in cont[j]) + " |\n")
            changed = [s for s, a, b in zip(ids66, m66["dominant"], dom70_mapped) if a != b]
            f.write(f"\nStudies whose aligned dominant topic changed: {', '.join(changed) or 'none'}\n\n")
            f.write("## New studies\n\n| Study | dominant 70-study topic (aligned 66 label) | max prob | "
                    "topic distribution |\n|---|---|---|---|\n")
            for i, sid in enumerate(ids70):
                if sid in NEW_IDS:
                    t = int(m70["dominant"][i])
                    f.write(f"| {sid} | {t} ({labels66[map70to66[t]]}) | {m70['doc_topic'][i].max():.3f} | "
                            f"{[round(float(x), 3) for x in m70['doc_topic'][i]]} |\n")

        print(f"[{rep}] 66 refit OK {counts66}; 70 seed={seed70} counts={counts70}; "
              f"ARI={ari:.4f} NMI={nmi:.4f} same={same}/66; reseed-ARI median={np.median(bench):.4f} "
              f"range={bench.min():.4f}-{bench.max():.4f}; ARI(70, seed {FROZEN_66[rep]['seed']})={ari_same_seed:.4f}")
        print(f"Wrote {md}")


if __name__ == "__main__":
    main()
