MANGO BANGLADESH BILINGUAL RAG PACK — REVIEW BUILD

CONTENTS
- chunks_metadata.json: 165 retained original chunks + 13 curated bilingual source summaries = 178 indexable records.
- chunks_quarantine_manual_review.json: 2 low-quality original extractions excluded from the index; raw text retained.
- mango_bangladesh_source_manifest.json: 9 direct-PDF sources + 1 thesis bibliographic lead.
- download_ingest_sources.py: optional Kaggle downloader/page-aware text extractor for the listed PDFs.
- Mango_Four_Agent_v4_BILINGUAL.ipynb: patched notebook with BGE-M3 retrieval and a Bangla/English dual-query smoke test.
- chunk_quality_report.xlsx: chunk audit, quarantined rows, source manifest and summary.

WHAT WAS CHANGED
1. Audited the 167 original records. 165 are retained; 2 weak extractions are quarantined rather than guessed or silently repaired.
2. Preserved each retained row's raw source in text_original; cleaned text is stored separately in text.
3. Added 13 source-linked bilingual summaries (English evidence text + Bangla translation) from Bangladesh-specific and South Asian regional sources.
4. BGE-M3 embedding text for the new summaries contains both languages. The notebook separately searches the original user query and the planner's English rendering, then merges hits by best dense score.
5. The notebook does not re-use the old English-only FAISS index. It builds a fresh BGE-M3 index and stores a content/order fingerprint.
6. The existing DeBERTa NLI model is still English-oriented. The retrieval change does not establish that Bengali claim translation or Bengali NLI verification is reliable.

IMPORTANT LIMITS
- The 165 legacy source chunks remain in their original English; they were not blindly machine-translated. This avoids unverified changes to scientific taxa, chemical names, doses and legal/technical details. New Bangladesh/regional additions are bilingual.
- The 13 new additions are curated paraphrase summaries from source material, not a full transcription of the source PDFs.
- Two original chunks are quarantined: NIPHM_Mango_AESA_IPM_0067 and NIPHM_Mango_AESA_IPM_0094. See chunks_quarantine_manual_review.json.
- The source PDFs have not been downloaded and fully re-chunked in this runtime. The downloader is optional and requires Internet in Kaggle.
- Extracted PDF chunks from that downloader are marked index_eligible=false. Inspect them for OCR/layout errors and set index_eligible=true only for passages that have been manually approved. The notebook automatically excludes false rows from FAISS and the evidence catalog.
- Some source research and extension materials are historical or regional, not current national recommendations. Non-Bangladesh pesticide practices, experimental treatments and quarantine protocols must not be presented as current farmer instructions. Verify current DAE registration, crop label, dose, pre-harvest interval and safety details.

KAGGLE SETUP
1. Attach this ZIP as a Kaggle dataset (or extract its contents under /kaggle/working). Enable Internet for model/source downloads.
2. Install PDF parsing requirements: !pip -q install pypdf requests
3. Optional: run !python download_ingest_sources.py --base-json chunks_metadata.json
4. Inspect mango_bangladesh_ingest/download_report.json and every extracted passage. Mark only approved rows index_eligible=true.
5. Set CHUNKS_META to the reviewed expanded JSON if needed, or place it at /kaggle/working/mango_bangladesh_ingest/chunks_metadata_expanded.json. The patched notebook prioritizes that file.
6. Run the notebook top-to-bottom on the required two-GPU Kaggle setup. It builds a new BGE-M3 FAISS index under /kaggle/working/mango_faiss_bge_m3.
7. Run the final Bangla-query smoke tests and inspect the retrieved chunk IDs/source contexts before full QA evaluation.

NO FALSE CLAIMS
This package does not include a newly built mango.index. The old mango.index must not be paired with this changed corpus/model. A fresh FAISS index is generated only when the patched notebook is run in Kaggle with FAISS, SentenceTransformers, model access and the required GPUs available.
