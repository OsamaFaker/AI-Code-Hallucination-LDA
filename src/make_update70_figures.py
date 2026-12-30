"""Figures for the 70-study update (recommended Option 3).

Primary analysis = the frozen 66-study models, with S72-S75 projected onto them.
Sensitivity analysis = the full protocol re-run on 70 studies (Option 2).

The style, layout and drawing code are those of src/make_manuscript_figures.py:
that module is imported, so the rcParams, prevalence_bar() and _heatmap() are
the same objects. Every plotted number is read from a saved result file under
update_70/; nothing is refitted here.

Output: update_70/recommended_option3_report/figures/{main,supplementary}/
"""

from __future__ import annotations

import shutil
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Patch, Rectangle

import make_manuscript_figures as mmf  # applies the manuscript rcParams on import

ROOT = mmf.ROOT
U70 = ROOT / "update_70"
PROJ = U70 / "option1_projection"
OPT2 = U70 / "option2_full_protocol_70" / "results"
OUT = U70 / "recommended_option3_report" / "figures"
MAIN, SUPP = OUT / "main", OUT / "supplementary"

META_LABELS = [
    "T0  Hallucination benchmarks & mitigation",
    "T1  Programming education feedback",
    "T2  Developer trust & experience",
    "T3  Correctness, testing & non-determinism",
]
FT_LABELS = [
    "FT0  Programming education",
    "FT1  Repair & verification",
    "FT2  Package hallucination & security",
    "FT3  Iterative/retrieval mitigation",
]
ROW_LABELS = ["T0\nHallucination/mitigation", "T1\nEducation/feedback", "T2\nDeveloper trust",
              "T3\nCorrectness/testing"]
COL_LABELS = ["FT0\nEducation", "FT1\nRepair/verification", "FT2\nPackage/security", "FT3\nMitigation"]
NEW_IDS = ["S72", "S73", "S74", "S75"]


# ---------------------------------------------------------------------------
# Primary analysis (frozen 66-study models + projected S72-S75)
# ---------------------------------------------------------------------------

def doc_topics(rep: str) -> pd.DataFrame:
    df = pd.read_csv(PROJ / f"doc_topics_70_{rep}.csv")
    assert len(df) == 70 and list(df["Study_ID"].iloc[-4:]) == NEW_IDS
    return df


def fig_prevalence_70() -> None:
    for rep, labels, out in [("metadata", META_LABELS, MAIN / "topic_prevalence_70"),
                             ("fulltext", FT_LABELS, SUPP / "S1_fulltext_topic_prevalence_70")]:
        df = doc_topics(rep)
        prev = df[[f"p_topic{t}" for t in range(4)]].mean(axis=0).to_numpy()
        counts = np.bincount(df["dominant_topic"], minlength=4).tolist()
        expected = {"metadata": [22, 19, 15, 14], "fulltext": [17, 9, 17, 27]}[rep]
        assert counts == expected, (rep, counts)
        mmf.prevalence_bar(labels, [round(p * 100, 1) for p in prev], out)


def contingency_70():
    ctab = pd.read_csv(PROJ / "cross_representation_contingency_70.csv", index_col=0).to_numpy(dtype=int)
    m, f = doc_topics("metadata"), doc_topics("fulltext")
    check = np.zeros((4, 4), dtype=int)
    for a, b in zip(m["dominant_topic"], f["dominant_topic"]):
        check[a, b] += 1
    assert (check == ctab).all()
    perm = pd.read_csv(PROJ / "cross_representation_permutation_70.csv").iloc[0]
    return ctab, perm


def fig_contingency_70() -> None:
    mat, perm = contingency_70()
    # ARI/NMI from the per-study assignments at full precision: the permutation CSV stores them
    # rounded to 4 decimals (0.1995), and rounding that again to 3 would wrongly give 0.200.
    from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score
    m, f = doc_topics("metadata"), doc_topics("fulltext")
    ari = adjusted_rand_score(m["dominant_topic"], f["dominant_topic"])
    nmi = normalized_mutual_info_score(m["dominant_topic"], f["dominant_topic"])
    assert abs(ari - perm["observed_ari"]) < 5e-5 and abs(nmi - perm["observed_nmi"]) < 5e-5
    mmf._heatmap(
        mat, ROW_LABELS, COL_LABELS,
        annotation=(f"ARI = {ari:.3f}     NMI = {nmi:.3f}     "
                    f"Permutation test (10,000 reps): empirical p ≈ {perm['p_ari']:.4f}"),
        out_stub=MAIN / "topic_contingency_70", cell_fmt=lambda v: f"{v:d}", cbar_label="No. of studies",
    )
    pct = 100.0 * mat / mat.sum(axis=1, keepdims=True)
    mmf._heatmap(
        pct, ROW_LABELS, COL_LABELS,
        annotation="Cell values are row percentages (share of each metadata topic's studies by full-text dominant topic).",
        out_stub=SUPP / "S3_topic_contingency_rowpct_70", cell_fmt=lambda v: f"{v:.0f}%",
        cbar_label="Row %", vmax=100.0,
    )


def fig_projected_new_studies() -> None:
    fills = [("#262626", None), ("#8c8c8c", None), ("white", "////"), ("#d9d9d9", "...")]
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 2.9), sharey=True)
    for ax, rep, labels, title in [(axes[0], "metadata", META_LABELS, "A  Metadata (frozen 66-study model)"),
                                   (axes[1], "fulltext", FT_LABELS, "B  Full text (frozen 66-study model)")]:
        df = pd.read_csv(PROJ / f"projection_{rep}.csv").set_index("Study_ID").loc[NEW_IDS]
        y = np.arange(4)[::-1]
        left = np.zeros(4)
        for t in range(4):
            vals = df[f"p_topic{t}"].to_numpy()
            color, hatch = fills[t]
            ax.barh(y, vals, left=left, height=0.55, color=color, hatch=hatch, edgecolor="black",
                    linewidth=0.6, zorder=3)
            left += vals
        for yi, (_, r) in zip(y, df.iterrows()):
            ax.text(1.02, yi, f"{labels[int(r['dominant_topic'])].split()[0]} ({r[[f'p_topic{t}' for t in range(4)]].max():.2f})",
                    va="center", ha="left", fontsize=7.6)
        ax.set_yticks(y)
        ax.set_yticklabels(NEW_IDS)
        ax.set_xlim(0, 1.0)
        ax.set_xlabel("Topic probability")
        ax.set_title(title, fontsize=8.6, fontweight="bold", loc="left")
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.tick_params(axis="y", length=0)
        handles = [Patch(facecolor=fills[t][0], hatch=fills[t][1], edgecolor="black", label=labels[t].split()[0])
                   for t in range(4)]
        ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=4, frameon=False,
                  fontsize=7.6, handlelength=1.6)
    fig.text(0.5, -0.04, "Labels at bar ends give the dominant topic and its probability "
             "(mean of 20 inference draws; identical dominant topic in every draw).",
             ha="center", va="top", fontsize=7.2, style="italic")
    fig.tight_layout(pad=0.5, w_pad=4.0)
    mmf.save(fig, SUPP / "S4_projected_new_studies")


# ---------------------------------------------------------------------------
# Sensitivity analysis (Option 2: full protocol re-run on 70 studies)
# ---------------------------------------------------------------------------

def fig_model_selection(rep: str, out_stub: Path) -> None:
    """Same panels and styling as manuscript Figure B, for an Option 2 k-sweep."""
    df = pd.read_csv(OPT2 / rep / "k_sweep_summary.csv").sort_values("k")
    assert len(df) == 19
    k = df["k"].to_numpy()
    fig, axes = plt.subplots(2, 2, figsize=(7.0, 5.6), sharex=True)

    def style(ax, ylabel, panel):
        ax.set_ylabel(ylabel)
        ax.set_xlim(1, 21)
        ax.set_xticks(range(2, 21, 2))
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.axvline(4, color="black", linestyle="--", linewidth=1.0, zorder=1)
        ax.text(0.02, 0.96, panel, transform=ax.transAxes, fontsize=9, fontweight="bold", va="top", ha="left")

    for ax, mean, sd, ylab, panel in [
        (axes[0, 0], "mean_cv", "sd_cv", r"Mean $C_v$ coherence", "A"),
        (axes[0, 1], "mean_cnpmi", "sd_cnpmi", r"Mean $C_{NPMI}$ coherence", "B"),
        (axes[1, 0], "mean_stability", "sd_stability", "Cross-seed stability", "C"),
    ]:
        ax.errorbar(k, df[mean], yerr=df[sd], color=mmf.GRAY_1, marker="o", markersize=4, linewidth=1.1,
                    capsize=2.5, elinewidth=0.8, ecolor=mmf.GRAY_2)
        style(ax, ylab, panel)
    axes[1, 0].set_xlabel("Number of topics (k)")
    ax = axes[1, 1]
    ax.plot(k, df["zero_dominance_topics"], color=mmf.GRAY_1, marker="o", markersize=4, linewidth=1.1,
            label="Zero-dominance topics")
    ax.plot(k, df["topics_lt5"], color=mmf.GRAY_2, marker="s", markersize=4, linewidth=1.1, linestyle="--",
            label="Thin topics (<5 dominant studies)")
    style(ax, "Topic count", "D")
    ax.set_xlabel("Number of topics (k)")
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.90), frameon=False, handlelength=2.4)
    a = axes[0, 0]
    lo, hi = a.get_ylim()
    a.annotate("k = 4", xy=(4, hi), xytext=(4.6, lo + 0.82 * (hi - lo)), fontsize=7.5, ha="left")
    fig.text(0.5, -0.01, "Finalists after Pareto filtering and the pre-specified stability-based reduction: "
             "k = 2, 3, 4, 5 (70 studies; full protocol re-run)", ha="center", va="top", fontsize=7.5,
             style="italic")
    fig.tight_layout(pad=0.5, h_pad=1.6, w_pad=1.8)
    mmf.save(fig, out_stub)


def fig_alignment() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.9))
    for ax, rep, title in [(axes[0], "metadata", "A  Metadata"), (axes[1], "fulltext", "B  Full text")]:
        js = pd.read_csv(OPT2 / "comparison_66_vs_70" / f"js_similarity_matrix_{rep}.csv", index_col=0)
        align = pd.read_csv(OPT2 / "comparison_66_vs_70" / f"topic_alignment_{rep}.csv")
        mat = js.to_numpy(dtype=float)
        ax.imshow(mat, cmap="Greys", vmin=0, vmax=1, aspect="equal")
        ax.set_xticks(range(4))
        ax.set_xticklabels(list(js.columns), fontsize=8)
        ax.set_yticks(range(4))
        ax.set_yticklabels([f"Topic {i}" for i in range(4)], fontsize=8)
        ax.set_xlabel("Manuscript topic (66 studies)")
        ax.set_ylabel("Re-run topic (70 studies)")
        ax.set_title(title, fontsize=8.6, fontweight="bold", loc="left")
        for s in ax.spines.values():
            s.set_visible(False)
        ax.tick_params(length=0)
        matched = {(int(r.topic_70), int(r.topic_66)) for r in align.itertuples()}
        for i in range(4):
            for j in range(4):
                v = mat[i, j]
                ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=8.6,
                        color="white" if v > 0.55 else "black",
                        fontweight="bold" if (i, j) in matched else "normal")
                if (i, j) in matched:
                    ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, edgecolor="black", linewidth=1.6))
    fig.text(0.5, -0.02, "Cells: Jensen–Shannon similarity of topic–word distributions over the shared vocabulary; "
             "outlined cells: Hungarian-matched pairs.", ha="center", va="top", fontsize=7.4, style="italic")
    fig.tight_layout(pad=0.5, w_pad=2.5)
    mmf.save(fig, SUPP / "S6_option2_topic_alignment_66_vs_70")


def fig_robustness_option2() -> None:
    """Same layout as manuscript Figure S2, values from the Option 2 re-run."""
    vals = {}
    for rep in ("metadata", "fulltext"):
        sub = pd.read_csv(OPT2 / rep / "subsampling_k4.csv")
        te = pd.read_csv(OPT2 / rep / "training_effort_sensitivity.csv")
        dc = pd.read_csv(OPT2 / rep / "dictionary_sensitivity.csv")
        te4 = te[te["k"] == 4].iloc[0]
        d4 = dc[dc["k"] == 4].sort_values(["no_below", "no_above"])
        vals[rep] = (
            [sub["js_similarity"].mean(), sub["ari"].mean(), sub["nmi"].mean()],
            [te4["js_similarity"], te4["dominant_topic_agreement_ari"], te4["dominant_topic_agreement_nmi"]],
            [d4.iloc[0]["js_similarity"], d4.iloc[0]["dominant_topic_agreement_ari"],
             d4.iloc[1]["js_similarity"], d4.iloc[1]["dominant_topic_agreement_ari"]],
        )
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.6), sharey=True)

    def bars(ax, cats, mv, fv, title):
        x = np.arange(len(cats))
        w = 0.34
        ax.bar(x - w / 2, mv, width=w, color=mmf.GRAY_1, edgecolor="black", linewidth=0.6, zorder=3)
        ax.bar(x + w / 2, fv, width=w, color="white", edgecolor="black", linewidth=0.6, hatch="////", zorder=3)
        ax.set_xticks(x)
        ax.set_xticklabels(cats, fontsize=7.8)
        ax.set_ylim(0, 1.0)
        ax.set_title(title, fontsize=8.6, fontweight="bold", loc="left")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.yaxis.grid(True, color=mmf.GRAY_GRID, linewidth=0.6, zorder=0)
        ax.set_axisbelow(True)

    m, f = vals["metadata"], vals["fulltext"]
    bars(axes[0], ["JS", "ARI", "NMI"], m[0], f[0], "A  Subsampling (80%, n=100 draws)")
    bars(axes[1], ["JS", "ARI", "NMI"], m[1], f[1], "B  Training-effort sensitivity")
    bars(axes[2], ["JS\n(nbr. 1)", "ARI\n(nbr. 1)", "JS\n(nbr. 2)", "ARI\n(nbr. 2)"], m[2], f[2],
         "C  Dictionary-threshold sensitivity")
    axes[0].set_ylabel("Score")
    for ax in axes[1:]:
        ax.tick_params(labelleft=False)
    fig.legend(handles=[Patch(facecolor=mmf.GRAY_1, edgecolor="black", label="Metadata"),
                        Patch(facecolor="white", edgecolor="black", hatch="////", label="Full text")],
               loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.06), fontsize=8.5)
    fig.text(0.5, -0.05, "70 studies, full protocol re-run (k=4). Dictionary nbr. 1: no_below=5, no_above=0.4; "
             "nbr. 2: no_below=6, no_above=0.5 (neighbours of the selected no_below=6, no_above=0.4 dictionary).",
             ha="center", va="top", fontsize=7.2, style="italic")
    fig.tight_layout(pad=0.5, w_pad=1.2)
    mmf.save(fig, SUPP / "S7_option2_robustness_summary")


def fig_contingency_option2() -> None:
    mat = pd.read_csv(OPT2 / "cross_representation" / "contingency_matrix.csv", index_col=0).to_numpy(dtype=int)
    perm = pd.read_csv(OPT2 / "cross_representation" / "permutation_test.csv").iloc[0]
    align = {rep: pd.read_csv(OPT2 / "comparison_66_vs_70" / f"topic_alignment_{rep}.csv")
             for rep in ("metadata", "fulltext")}
    m70to66 = {int(r.topic_70): int(r.topic_66) for r in align["metadata"].itertuples()}
    f70to66 = {int(r.topic_70): int(r.topic_66) for r in align["fulltext"].itertuples()}
    rows = [f"Topic {i}\n(≈ T{m70to66[i]})" for i in range(4)]
    cols = [f"Topic {j}\n(≈ FT{f70to66[j]})" for j in range(4)]
    mmf._heatmap(
        mat, rows, cols,
        annotation=(f"70 studies, full protocol re-run (k=4). ARI = {perm['observed_ari']:.3f}     "
                    f"NMI = {perm['observed_nmi']:.3f}     Permutation test (10,000 reps): p = {perm['p_ari']:.4f}. "
                    "'≈' gives the Hungarian-aligned manuscript topic."),
        out_stub=SUPP / "S8_option2_topic_contingency", cell_fmt=lambda v: f"{v:d}", cbar_label="No. of studies",
    )


# ---------------------------------------------------------------------------
# Workflow schematic (redrawn; the manuscript version is a manually authored image)
# ---------------------------------------------------------------------------

def fig_workflow() -> None:
    fig = plt.figure(figsize=(12.0, 7.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 120)
    ax.set_ylim(0, 74)
    ax.axis("off")

    def section(x, y, w, h, title):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fill=False,
                                    linestyle=(0, (4, 3)), linewidth=0.9, edgecolor="#555555"))
        ax.text(x + 1.4, y + h - 1.6, title, fontsize=11, fontweight="bold", va="top", ha="left")

    def box(x, y, w, h, title, lines, fill="white"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.9", facecolor=fill,
                                    edgecolor="black", linewidth=0.9))
        ax.text(x + w / 2, y + h - 1.5, title, fontsize=8.6, fontweight="bold", va="top", ha="center")
        title_h = 2.6 * (title.count("\n") + 1) + 1.5
        body = [ln for ln in lines if ln]
        ax.text(x + w / 2, y + (h - title_h) / 2, "\n".join(body), fontsize=7.4, va="center", ha="center",
                linespacing=1.35)

    def arrow(x0, y0, x1, y1, style="-|>"):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=10, linewidth=1.0,
                                     color="black", shrinkA=0, shrinkB=0))

    # 1. Corpus preparation and preprocessing
    section(1, 51, 118, 22, "1. Corpus Preparation and Preprocessing")
    bw, gap, y1, h1 = 21.2, 2.3, 53, 15
    boxes1 = [
        ("Corpus Definition", ["66 primary studies (model fitting)", "+4 added after reconciliation", "(S72–S75; 70 in total)",
                               "titles + abstracts + keywords", "full-text sensitivity analysis"]),
        ("Text Preprocessing", ["spaCy lemmatization", "stop-word removal", "POS filtering", "text normalization"]),
        ("Representation Variants", ["HF-A vs HF-B", "unigram vs unigram+bigram", "final: unigram"]),
        ("Dictionary Construction", ["grid search", "no_below = 2–6", "no_above = 0.40–1.00", "final = 6 / 0.40"]),
        ("Bag-of-Words Corpus", ["metadata vocabulary = 208", "full-text vocabulary = 1,503"]),
    ]
    for i, (t, ls) in enumerate(boxes1):
        x = 2.5 + i * (bw + gap)
        box(x, y1, bw, h1, t, ls)
        if i:
            arrow(x - gap, y1 + h1 / 2, x, y1 + h1 / 2)

    # 2. Topic modelling and model selection
    section(1, 26, 58, 23.5, "2. Topic Modelling and Model Selection")
    bw2, gap2, y2, h2 = 12.6, 1.6, 27.5, 17.5
    boxes2 = [
        ("Model Estimation", ["LDA", "k = 2–20", "20 seeds per k", "380 models per", "representation",
                              "passes = 20,", "iterations = 200"]),
        ("Model Evaluation", [r"coherence ($C_v$, $C_{NPMI}$)", "cross-seed stability", "topic diversity", "redundancy",
                              "prevalence and", "thin-topic diagnostics"]),
        ("Candidate-k Selection", ["Pareto comparison", "stability-based", "reduction", "finalists for human",
                                   "evaluation"]),
        ("Representative\nModel Selection", ["", "structural-medoid", "seed selection", "metadata seed = 1212",
                                             "full-text seed = 505"]),
    ]
    for i, (t, ls) in enumerate(boxes2):
        x = 2.5 + i * (bw2 + gap2)
        box(x, y2, bw2, h2, t, ls)
        if i:
            arrow(x - gap2, y2 + h2 / 2, x, y2 + h2 / 2)

    # 3. Robustness analysis and topic characterization
    section(61, 26, 58, 23.5, "3. Robustness Analysis and Topic Characterization")
    boxes3 = [
        ("Robustness Analysis", ["80% subsampling", "(100 reps)", "training-effort", "dictionary sensitivity",
                                 "full-text length", "sensitivity"]),
        ("Topic\nCharacterization", ["", "top terms", "FREX", "topic labels", "prevalence", "dominant studies"]),
        ("Cross-Representation\nComparison", ["", "ARI, NMI", "shared-vocabulary", "analysis", "permutation test"]),
        ("Human Evaluation", ["two raters (blinded)", "interpretability", "coherence", "distinctiveness",
                              "specificity"]),
    ]
    for i, (t, ls) in enumerate(boxes3):
        x = 62.5 + i * (bw2 + gap2)
        box(x, y2, bw2, h2, t, ls)
        if i:
            arrow(x - gap2, y2 + h2 / 2, x, y2 + h2 / 2)
    arrow(2.5 + 3 * (bw2 + gap2) + bw2, y2 + h2 / 2, 62.5, y2 + h2 / 2)

    # connector from section 1 to section 2
    xr = 2.5 + 4 * (bw + gap) + bw / 2
    ax.plot([xr, xr, 30], [y1, 50.3, 50.3], color="black", linewidth=1.0)
    arrow(30, 50.3, 30, 49.5)

    # 4. Corpus update (S72-S75)
    section(1, 1, 118, 23, "4. Corpus Update: Four Studies Added After the Second-Rater Reconciliation (S72–S75)")
    box(2.5, 2.5, 36, 16.5, "Primary Analysis: Out-of-Sample Projection",
        ["frozen 66-study models kept unchanged", "(topics, labels, human evaluation)",
         "S72–S75 prepared with the frozen pipeline", "and frozen 66-study dictionary",
         "topic distributions inferred (20 draws)"], fill="#f2f2f2")
    box(42, 2.5, 36, 16.5, "Sensitivity Analysis: Full Protocol Re-run",
        ["Stages 1–7 repeated on 70 studies", "dictionary, preprocessing and priors re-selected",
         "k = 2–20, 20 seeds; finalists k = 2–5",
         "metadata seed = 909; full-text seed = 1717",
         "robustness and cross-representation repeated"], fill="#f2f2f2")
    box(81.5, 2.5, 36, 16.5, "Comparison with the Manuscript Models",
        ["Hungarian topic alignment (JS similarity)", "document-assignment agreement (ARI, NMI)",
         "reference: re-seeding variability", "of the 66-study models",
         "frozen-configuration refit (supplement)"], fill="#f2f2f2")
    arrow(38.5, 10.75, 42, 10.75)
    arrow(78, 10.75, 81.5, 10.75)
    mmf.save(fig, MAIN / "lda_workflow_70")


# ---------------------------------------------------------------------------

def copy_unchanged() -> None:
    """Manuscript figures that the primary analysis leaves unchanged (66-study models not refitted)."""
    for src, dst in [(ROOT / "figures" / "metadata" / "model_selection_diagnostics", MAIN / "model_selection_diagnostics"),
                     (ROOT / "figures" / "robustness" / "robustness_summary", SUPP / "S2_robustness_summary")]:
        dst.parent.mkdir(parents=True, exist_ok=True)
        for ext in (".pdf", ".png"):
            shutil.copyfile(src.with_suffix(ext), dst.with_suffix(ext))
        print(f"copied (unchanged) {dst.with_suffix('.pdf').relative_to(ROOT)}")


if __name__ == "__main__":
    copy_unchanged()
    fig_workflow()
    fig_prevalence_70()
    fig_contingency_70()
    fig_projected_new_studies()
    fig_model_selection("metadata", SUPP / "S5a_option2_model_selection_metadata")
    fig_model_selection("fulltext", SUPP / "S5b_option2_model_selection_fulltext")
    fig_alignment()
    fig_robustness_option2()
    fig_contingency_option2()
