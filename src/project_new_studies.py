"""
70-study update, option A -- out-of-sample projection (fold-in) of the four
added studies (S72-S75) onto the FROZEN 66-study final models.

The 66-study models are rebuilt exactly as frozen (66-study texts, 66-study
plural-merge map, 66-study dictionary, frozen seeds 1212 / 505), verified
against the frozen dominant-study counts, and NOT refitted. Each new study is
preprocessed with the same frozen pipeline (both final configurations are
unigram, so tokenization is per-document; the plural-merge map is the frozen
66-study map), converted to bag-of-words with the frozen 66-study dictionary
(out-of-vocabulary terms are dropped and reported), and its topic
distribution is inferred with LdaModel.get_document_topics.

Inference initialisation is stochastic in gensim, so every new study is
inferred N_INFER times and the spread is reported.

Inputs : the frozen 66-study corpus (corpus/, extraction/fulltext/S01..S71),
         update_70/corpus/new_studies_metadata_documents.csv and
         extraction/fulltext/S72..S75.txt (both written by src/add_studies_70.py).
Outputs: update_70/option1_projection/projection_{representation}.csv and
         update_70/option1_projection/PROJECTION_REPORT.md.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np
from gensim.corpora import Dictionary
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

sys.path.insert(0, str(Path(__file__).parent))
from preprocessing import preprocess_variant, get_plural_merge_map
from lda_utils import fit_lda
from stage1_select import load_sweep, decide_variant
from stage1_sweep import load_metadata_texts, load_fulltext_texts
from stage2_select import select_convergence, select_priors
ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "update_70" / "option1_projection"
NEW_META_CSV = ROOT / "update_70" / "corpus" / "new_studies_metadata_documents.csv"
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


def load_new_studies(representation: str) -> list[tuple[str, str]]:
    if representation == "metadata":
        with open(NEW_META_CSV, newline="", encoding="utf-8") as f:
            rows = {r["Study_ID"]: r["combined_text"] for r in csv.DictReader(f)}
        return [(sid, rows[sid]) for sid in NEW_IDS]
    return [(sid, (ROOT / "extraction" / "fulltext" / f"{sid}.txt").read_text(encoding="utf-8"))
            for sid in NEW_IDS]
N_INFER = 20
PERMUTATION_SEED = 42
N_PERMUTATIONS = 10000


def build_frozen(representation: str):
    ids66, texts66 = load_metadata_texts() if representation == "metadata" else load_fulltext_texts()
    assert len(ids66) == 66 and not set(ids66) & set(NEW_IDS), "expects the frozen 66-study corpus"
    new = load_new_studies(representation)

    d1 = decide_variant(representation, load_sweep(representation))
    fc = d1["final_config"]
    assert not d1["use_bigrams"], "per-document projection assumes the frozen unigram configuration"
    priors, conv = select_priors(representation), select_convergence(representation)
    plural_map = get_plural_merge_map(texts66)  # frozen 66-study map
    tokens66 = preprocess_variant(texts66, d1["chosen_hf"], False, plural_map)
    dictionary = Dictionary(tokens66)
    dictionary.filter_extremes(no_below=fc["no_below"], no_above=fc["no_above"])
    corpus66 = [dictionary.doc2bow(t) for t in tokens66]
    model = fit_lda(corpus66, dictionary, num_topics=K, seed=FROZEN_66[representation]["seed"],
                    passes=conv["passes"], iterations=conv["iterations"],
                    alpha=priors["alpha"], eta=priors["eta"])

    def doc_topics(bow):
        v = np.zeros(K)
        for t, p in model.get_document_topics(bow, minimum_probability=0.0):
            v[t] = p
        return v

    dt66 = np.array([doc_topics(b) for b in corpus66])
    counts66 = [int((dt66.argmax(axis=1) == t).sum()) for t in range(K)]
    assert counts66 == FROZEN_66[representation]["counts"], f"{representation}: {counts66} != frozen"

    new_tokens = preprocess_variant([t for _, t in new], d1["chosen_hf"], False, plural_map)
    projected = []
    for (sid, _), toks in zip(new, new_tokens):
        bow = dictionary.doc2bow(toks)
        in_vocab = sum(c for _, c in bow)
        draws = np.array([doc_topics(bow) for _ in range(N_INFER)])
        projected.append({"Study_ID": sid, "n_tokens": len(toks), "n_tokens_in_vocab": in_vocab,
                          "mean": draws.mean(axis=0), "sd": draws.std(axis=0),
                          "dominant_all_draws": sorted(set(draws.argmax(axis=1).tolist()))})
    return ids66, dt66, projected


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    res = {}
    for rep in ["metadata", "fulltext"]:
        ids66, dt66, projected = build_frozen(rep)
        labels = FROZEN_66[rep]["labels"]
        dom66 = dt66.argmax(axis=1)
        dom_new = np.array([int(p["mean"].argmax()) for p in projected])
        counts70 = [int((np.concatenate([dom66, dom_new]) == t).sum()) for t in range(K)]
        prev66 = dt66.mean(axis=0)
        prev70 = np.vstack([dt66, np.array([p["mean"] for p in projected])]).mean(axis=0)
        res[rep] = {"ids": ids66 + [p["Study_ID"] for p in projected],
                    "dominant": np.concatenate([dom66, dom_new]),
                    "projected": projected, "counts70": counts70, "prev66": prev66, "prev70": prev70}
        with open(OUT_DIR / f"projection_{rep}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Study_ID", "n_tokens", "n_tokens_in_frozen_vocab", "dominant_topic", "dominant_label",
                        "dominant_stable_across_draws"] + [f"p_topic{t}" for t in range(K)]
                       + [f"sd_topic{t}" for t in range(K)])
            for p in projected:
                t = int(p["mean"].argmax())
                w.writerow([p["Study_ID"], p["n_tokens"], p["n_tokens_in_vocab"], t, labels[t],
                            len(p["dominant_all_draws"]) == 1]
                           + [round(float(x), 4) for x in p["mean"]] + [round(float(x), 4) for x in p["sd"]])
        # all 70 studies: frozen 66-study distributions + projected S72-S75 (used by the figures)
        with open(OUT_DIR / f"doc_topics_70_{rep}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Study_ID", "source", "dominant_topic"] + [f"p_topic{t}" for t in range(K)])
            for sid, row in zip(ids66, dt66):
                w.writerow([sid, "frozen_66_model", int(row.argmax())] + [round(float(x), 6) for x in row])
            for p in projected:
                w.writerow([p["Study_ID"], "projected", int(p["mean"].argmax())]
                           + [round(float(x), 6) for x in p["mean"]])
        print(f"[{rep}] frozen 66 model verified; counts 66 {FROZEN_66[rep]['counts']} -> 70 {counts70}")
        for p in projected:
            print(f"   {p['Study_ID']}: {[round(float(x), 3) for x in p['mean']]} "
                  f"(sd max {p['sd'].max():.3f}; in-vocab tokens {p['n_tokens_in_vocab']}/{p['n_tokens']})")

    m, f_ = res["metadata"], res["fulltext"]
    assert m["ids"] == f_["ids"]
    ari = adjusted_rand_score(m["dominant"], f_["dominant"])
    nmi = normalized_mutual_info_score(m["dominant"], f_["dominant"])
    rng = np.random.default_rng(PERMUTATION_SEED)
    perm_ari, perm_nmi = np.empty(N_PERMUTATIONS), np.empty(N_PERMUTATIONS)
    for i in range(N_PERMUTATIONS):
        pf = rng.permutation(f_["dominant"])
        perm_ari[i] = adjusted_rand_score(m["dominant"], pf)
        perm_nmi[i] = normalized_mutual_info_score(m["dominant"], pf)
    p_ari = ((perm_ari >= ari).sum() + 1) / (N_PERMUTATIONS + 1)
    p_nmi = ((perm_nmi >= nmi).sum() + 1) / (N_PERMUTATIONS + 1)
    cont = np.zeros((K, K), dtype=int)
    for a, b in zip(m["dominant"], f_["dominant"]):
        cont[a, b] += 1
    print(f"cross-representation (70, projected): ARI={ari:.4f} NMI={nmi:.4f} p_ARI={p_ari:.5f} p_NMI={p_nmi:.5f}")
    with open(OUT_DIR / "cross_representation_contingency_70.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([""] + [f"ft{j}" for j in range(K)])
        for i in range(K):
            w.writerow([f"meta{i}"] + cont[i].tolist())
    with open(OUT_DIR / "cross_representation_permutation_70.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["observed_ari", "observed_nmi", "p_ari", "p_nmi", "seed", "n_permutations"])
        w.writerow([round(float(ari), 4), round(float(nmi), 4), p_ari, p_nmi, PERMUTATION_SEED, N_PERMUTATIONS])

    with open(OUT_DIR / "PROJECTION_REPORT.md", "w", encoding="utf-8") as f:
        f.write("# Option A -- projection of S72-S75 onto the frozen 66-study models\n\n")
        f.write("The frozen 66-study models (metadata k=4 seed 1212; full text k=4 seed 505) were rebuilt, "
                "verified against the frozen dominant-study counts, and not refitted. The four added studies "
                f"were preprocessed with the frozen pipeline and inferred with the frozen models "
                f"({N_INFER} inference draws each; mean shown).\n\n")
        for rep in ["metadata", "fulltext"]:
            r, labels = res[rep], FROZEN_66[rep]["labels"]
            f.write(f"## {rep}\n\n| Study | tokens in frozen vocabulary | dominant topic | max prob | "
                    "topic distribution (mean of draws) | stable across draws |\n|---|---|---|---|---|---|\n")
            for p in r["projected"]:
                t = int(p["mean"].argmax())
                f.write(f"| {p['Study_ID']} | {p['n_tokens_in_vocab']}/{p['n_tokens']} | {labels[t]} | "
                        f"{p['mean'].max():.3f} | {[round(float(x), 3) for x in p['mean']]} | "
                        f"{'yes' if len(p['dominant_all_draws']) == 1 else 'no'} |\n")
            f.write("\n| Topic | dominant studies 66 -> 70 | prevalence 66 -> 70 |\n|---|---|---|\n")
            for t in range(K):
                f.write(f"| {labels[t]} | {FROZEN_66[rep]['counts'][t]} -> {r['counts70'][t]} | "
                        f"{r['prev66'][t]:.1%} -> {r['prev70'][t]:.1%} |\n")
            f.write("\n")
        f.write("## Cross-representation agreement (70 studies, projected)\n\n")
        f.write(f"- ARI = {ari:.4f}, NMI = {nmi:.4f} (66-study frozen: ARI 0.2384, NMI 0.2738)\n")
        f.write(f"- Permutation test ({N_PERMUTATIONS} permutations, seed {PERMUTATION_SEED}): "
                f"p(ARI) = {p_ari:.5f}, p(NMI) = {p_nmi:.5f}\n\n")
        f.write("Contingency (rows: metadata T0-T3, columns: full text FT0-FT3):\n\n| | FT0 | FT1 | FT2 | FT3 |\n"
                "|---|---|---|---|---|\n")
        for i in range(K):
            f.write(f"| T{i} | " + " | ".join(str(x) for x in cont[i]) + " |\n")
    print(f"Wrote {OUT_DIR / 'PROJECTION_REPORT.md'}")


if __name__ == "__main__":
    main()
