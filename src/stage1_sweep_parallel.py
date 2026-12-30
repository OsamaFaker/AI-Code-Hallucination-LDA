"""
STAGE 1 -- parallel driver for the preprocessing x dictionary grid search.

Runs exactly the same computation as stage1_sweep.py: the same cells, the
same sweep_one_config() function and the same pilot seeds and budget. Only
the cells are distributed over worker processes. Every cell is an independent,
seeded, single-threaded gensim computation, so a cell's result does not depend
on which process runs it or in which order. Rows are written in the canonical
serial order (variant x no_below x no_above), so the output file has the same
layout as a serial run.

Tokenization (spaCy) runs once, in the parent process, and the token lists
are handed to the workers.

Usage:
  python src/stage1_sweep_parallel.py [metadata|fulltext ...] [--workers N]
      [--only "A,False,6,0.4;B,False,6,0.4"] [--out-suffix _check]
--only and --out-suffix are for equivalence checks against a frozen serial
run. They restrict the cells and write to dictionary_sweep<suffix>.csv.
"""

from __future__ import annotations

import argparse
import csv
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from preprocessing import preprocess_variant, get_plural_merge_map
from stage1_sweep import (
    FIELDNAMES, NO_ABOVE_GRID, NO_BELOW_GRID, VARIANTS, load_fulltext_texts, load_metadata_texts,
    sweep_one_config,
)

ROOT = Path(__file__).resolve().parents[1]
_TOKENS: dict = {}


def _init(token_cache):
    global _TOKENS
    _TOKENS = token_cache


def _run_cell(args):
    representation, hf, bigrams, no_below, no_above = args
    return args, sweep_one_config(representation, hf, bigrams, _TOKENS[(hf, bigrams)], no_below, no_above)


def run(representation: str, workers: int, only: set | None, suffix: str) -> None:
    ids, texts = load_metadata_texts() if representation == "metadata" else load_fulltext_texts()
    t0 = time.time()
    plural_map = get_plural_merge_map(texts)
    token_cache = {(hf, bg): preprocess_variant(texts, hf, bg, plural_map) for hf, bg in VARIANTS}
    print(f"[{representation}] {len(ids)} documents tokenized in {time.time() - t0:.0f}s", flush=True)

    cells = [(representation, hf, bg, nb, na)
             for (hf, bg), nb, na in product(VARIANTS, NO_BELOW_GRID, NO_ABOVE_GRID)]
    if only is not None:
        cells = [c for c in cells if (c[1], c[2], c[3], c[4]) in only]
    # longest cells first (low no_below = largest vocabulary; bigrams) for better load balancing
    order = sorted(cells, key=lambda c: (c[3], not c[2]))

    out_csv = ROOT / "results" / representation / f"dictionary_sweep{suffix}.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)

    # Checkpoint: every finished cell is appended to a partial file at once, so
    # an interrupted run resumes without recomputing finished cells. A cell's
    # result is deterministic, so a resumed run gives the same rows.
    partial_csv = out_csv.with_name(out_csv.stem + "_partial.csv")
    results = {}
    if partial_csv.exists():
        with open(partial_csv, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                key = (representation, r["hf_variant"], r["bigrams"] == "True", int(r["no_below"]),
                       float(r["no_above"]))
                results[key] = r
        print(f"[{representation}] resuming: {len(results)} cells already in {partial_csv.name}", flush=True)
    todo = [c for c in order if c not in results]

    t0 = time.time()
    new_partial = not partial_csv.exists()
    with open(partial_csv, "a", newline="", encoding="utf-8") as pf, \
            ProcessPoolExecutor(max_workers=workers, initializer=_init, initargs=(token_cache,)) as ex:
        pw = csv.DictWriter(pf, fieldnames=FIELDNAMES)
        if new_partial:
            pw.writeheader()
        futures = [ex.submit(_run_cell, c) for c in todo]
        for fut in as_completed(futures):
            cell, row = fut.result()
            results[cell] = row
            pw.writerow(row)
            pf.flush()
            print(f"[{representation}] {len(results)}/{len(cells)} HF-{cell[1]} bigrams={cell[2]} "
                  f"no_below={cell[3]} no_above={cell[4]} -> vocab={row['vocab_size']} "
                  f"mean_cv={row['mean_cv']} mean_stability={row['mean_stability']} ({row['wall_seconds']}s; "
                  f"elapsed {(time.time() - t0) / 60:.1f} min)", flush=True)

    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        for c in cells:  # canonical serial order
            w.writerow(results[c])
    partial_csv.unlink()
    print(f"[{representation}] wrote {out_csv} ({len(cells)} cells) in {(time.time() - t0) / 60:.1f} min",
          flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("reps", nargs="*", default=["metadata", "fulltext"])
    ap.add_argument("--workers", type=int, default=18)
    ap.add_argument("--only", default=None)
    ap.add_argument("--out-suffix", default="")
    a = ap.parse_args()
    only = None
    if a.only:
        only = set()
        for item in a.only.split(";"):
            hf, bg, nb, na = item.split(",")
            only.add((hf, bg == "True", int(nb), float(na)))
    for rep in a.reps:
        run(rep, a.workers, only, a.out_suffix)


if __name__ == "__main__":
    main()
