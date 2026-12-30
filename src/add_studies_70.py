"""
Stage 0 (70-study update) -- add the four primary studies included after the
second-rater reconciliation (B022 -> S72, B038 -> S73, B068 -> S74,
B157 -> S75; see SMR_516_226_70_Reconciliation.xlsx) to the corpus.

The 66 original studies are NOT re-extracted here: their extraction was
verified to reproduce byte-for-byte with the frozen Stage-0 code before this
update, and the frozen 66-study corpus files are left untouched. This script
prepares only the four new studies, using the identical, unmodified Stage-0
functions (extract_fulltext.process_pdf, extract_metadata.clean_front_matter /
extract_abstract_with_author_fallback / extract_block), so the new documents
are prepared exactly like the original 66.

Inputs : new_primary_studies/*.pdf (copyrighted; git-ignored, not redistributed)
Outputs: update_70/corpus/new_studies_*.csv (same columns as the corresponding
         frozen corpus/extraction files), and extraction/fulltext/S72..S75.txt
         (git-ignored, like the other full texts).

No LDA fitting here -- deterministic text preparation only.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from corpus_audit import sha256_of, raw_token_count
from extract_fulltext import process_pdf
from extract_metadata import (
    clean_front_matter, extract_abstract_with_author_fallback, extract_block, KEYWORDS_START_RE,
)

ROOT = Path(__file__).resolve().parents[1]
NEW_PDF_DIR = ROOT / "new_primary_studies"

NEW_STUDIES = [
    {
        "Study_ID": "S72", "source_id": "B022",
        "pdf_filename": "Program Code Generation with Generative AIs.pdf",
        "title": "Program Code Generation with Generative AIs",
        "year": 2024, "venue": "Algorithms", "doi": "10.3390/a17020062",
    },
    {
        "Study_ID": "S73", "source_id": "B038",
        "pdf_filename": "Guiding_ChatGPT_for_Better_Code_Generation_An_Empirical_Study-2.pdf",
        "title": "Guiding ChatGPT for Better Code Generation: An Empirical Study",
        "year": 2024,
        "venue": "2024 IEEE International Conference on Software Analysis, Evolution and Reengineering (SANER)",
        "doi": "10.1109/SANER60148.2024.00018",
    },
    {
        "Study_ID": "S74", "source_id": "B068",
        "pdf_filename": "Large language model.pdf",
        "title": "Large Language Models can Help with Biostatistics and Coding Needed in Radiology Research",
        "year": 2025, "venue": "Academic Radiology", "doi": "10.1016/j.acra.2024.09.042",
    },
    {
        "Study_ID": "S75", "source_id": "B157",
        "pdf_filename": "AI-Assisted Programming with Test-based Refinement.pdf",
        "title": "AI-Assisted Programming with Test-Based Refinement",
        "year": 2025,
        "venue": "Bridging the Gap Between AI and Reality (AISoLA 2023), LNCS 14129, Springer",
        "doi": "10.1007/978-3-031-73741-1_24",
    },
]

# Manual verification log for the four new studies (same convention as
# extract_metadata.MANUALLY_VERIFIED_METADATA). Each entry was checked against
# page 1 of the source PDF.
MANUAL_NOTES = {
    "S72": "Added in the 70-study update (B022). Heading-anchored abstract and keywords "
           "checked against the PDF and confirmed correct.",
    "S73": "Added in the 70-study update (B038). Heading-anchored abstract and 'Index Terms' "
           "keywords checked against the PDF and confirmed correct.",
    "S74": "Added in the 70-study update (B068). Academic Radiology structured abstract with no "
           "'Abstract' heading, and its first sub-heading is 'Introduction:', which the generic "
           "boundary rule treats as the start of the body, so automated extraction returned nothing. "
           "Abstract taken as the structured abstract box from 'Introduction:' through the end of "
           "'Conclusion:' (the separate 'Summary statement' and copyright line excluded), checked "
           "against the PDF. No keywords section present in this paper -- confirmed genuinely absent.",
    "S75": "Added in the 70-study update (B157). Springer LNCS 'Abstract.' heading: the generic "
           "heading regex does not consume the trailing period, leaving a leading '. ' that was "
           "removed; abstract otherwise checked against the PDF and confirmed correct. No keywords "
           "section present in this paper -- confirmed genuinely absent.",
}

# Known residual full-text artifacts (same convention as
# extract_fulltext.KNOWN_RESIDUAL_ARTIFACTS): left in place, not hand-edited,
# so the four new documents receive exactly the same corpus-wide cleaning as
# the original 66.
KNOWN_RESIDUAL_ARTIFACTS_NEW = {
    "S72": "MDPI back matter (Funding / Data Availability / Conflicts of Interest statements) "
           "precedes the References heading and is retained (a few dozen words).",
    "S74": "Elsevier PDF uses soft hyphens (U+00AD) at line breaks (25 occurrences in 2,788 "
           "tokens), which the generic dehyphenation rule does not join -- the same unmodified "
           "behaviour already present in S20 and S54 of the original 66. A drop-cap splits the "
           "first word ('O riginal'), and a generative-AI-use declaration precedes the "
           "Acknowledgements boundary and is retained.",
}


def s74_structured_abstract(front_matter: str) -> str:
    m = re.search(r"(?s)^Introduction:\s.*?(?=^Summary statement:)", front_matter, flags=re.M)
    assert m, "S74 structured abstract not found"
    block = m.group(0).replace("­\n", "").replace("­", "")
    return re.sub(r"\s+", " ", block).strip()


def extract_metadata_row(study: dict) -> dict:
    sid = study["Study_ID"]
    pdf_path = NEW_PDF_DIR / study["pdf_filename"]
    text = clean_front_matter(pdf_path)
    abstract, abs_conf = extract_abstract_with_author_fallback(text)
    keywords, kw_conf = extract_block(text, KEYWORDS_START_RE)

    if sid == "S74":
        abstract = s74_structured_abstract(text)
    if sid == "S75":
        abstract = abstract.lstrip(". ").strip()

    keywords_available = keywords is not None
    if abstract is None:
        extraction_confidence = "low"
    elif abs_conf == "high" and (not keywords_available or kw_conf == "high"):
        extraction_confidence = "high"
    else:
        extraction_confidence = "medium"

    combined = [study["title"]] + ([abstract] if abstract else []) + ([keywords] if keywords else [])
    return {
        "Study_ID": sid,
        "pdf_filename": study["pdf_filename"],
        "title": study["title"],
        "abstract": abstract or "",
        "keywords": keywords or "",
        "keywords_available": keywords_available,
        "abstract_confidence": abs_conf,
        "keywords_confidence": kw_conf,
        "extraction_confidence": extraction_confidence,
        "manually_verified": True,
        "manual_verification_note": MANUAL_NOTES[sid],
        "combined_text": "\n\n".join(combined),
    }


OUT_DIR = ROOT / "update_70" / "corpus"


def write_rows(template: Path, out_name: str, new_rows: list[dict]) -> Path:
    """Write the new rows with exactly the columns of the frozen template file."""
    with open(template, newline="", encoding="utf-8") as f:
        fieldnames = csv.DictReader(f).fieldnames
    out = OUT_DIR / out_name
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(new_rows)
    return out


def main() -> None:
    audit_rows, meta_rows, ft_rows, manifest_rows, all_manifest_rows = [], [], [], [], []
    for st in NEW_STUDIES:
        sid = st["Study_ID"]
        pdf_path = NEW_PDF_DIR / st["pdf_filename"]
        assert pdf_path.exists(), pdf_path
        digest = sha256_of(pdf_path)
        chars, tokens = raw_token_count(pdf_path)

        audit_rows.append({
            "Study_ID": sid, "pdf_filename": st["pdf_filename"], "master_title": st["title"],
            "year": st["year"], "venue": st["venue"], "title_match_ratio": "",
            "match_confidence": "high (manually verified)",
            "manual_verification_note": f"Added in the 70-study update ({st['source_id']} -> {sid}); "
                                        "PDF matched to the reconciliation record by title, checked manually.",
            "sha256": digest, "raw_char_count": chars, "raw_token_count": tokens,
            "DUPLICATE_ASSIGNMENT_WARNING": "",
        })

        record, substantive = process_pdf(pdf_path)
        record["Study_ID"] = sid
        record["pdf_filename"] = st["pdf_filename"]
        ft_rows.append(record)
        (ROOT / "extraction" / "fulltext" / f"{sid}.txt").write_text(substantive, encoding="utf-8")

        meta_rows.append(extract_metadata_row(st))

        manifest_rows.append({
            "Study_ID": sid, "title": st["title"], "DOI": st["doi"], "publication_year": st["year"],
            "publication_venue": st["venue"], "pdf_filename": st["pdf_filename"], "pdf_sha256": digest,
            "primary_secondary_classification": "Primary", "page_count": record["n_pages"],
            "extraction_status": "ok", "extracted_characters": chars, "extracted_words": tokens,
        })
        all_manifest_rows.append({
            "study_id": sid, "study_category": "Primary", "title": st["title"], "year": st["year"],
            "doi": st["doi"], "included_in_lda": "Yes",
        })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for template, out_name, rows in [
        (ROOT / "corpus" / "corpus_audit.csv", "new_studies_corpus_audit.csv", audit_rows),
        (ROOT / "corpus" / "metadata_documents.csv", "new_studies_metadata_documents.csv", meta_rows),
        (ROOT / "corpus" / "primary_studies_manifest.csv", "new_studies_primary_manifest.csv", manifest_rows),
        (ROOT / "corpus" / "corpus_manifest.csv", "new_studies_corpus_manifest.csv", all_manifest_rows),
        (ROOT / "extraction" / "fulltext_extraction_report.csv",
         "new_studies_fulltext_extraction_report.csv", ft_rows),
    ]:
        print(f"Wrote {write_rows(template, out_name, rows)} ({len(rows)} rows)")
    for r in ft_rows:
        print(f"{r['Study_ID']}: pages={r['n_pages']} section={r['section_start_heading']}->"
              f"{r['section_end_heading']} ({r['section_detection']}) "
              f"substantive_tokens={r['substantive_token_count']} ocr_flag={r['needs_ocr_or_manual_inspection']}")


if __name__ == "__main__":
    main()
