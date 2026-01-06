from config import PDF_SIMILARITY_THRESHOLD, BORDERLINE_LOW, BORDERLINE_HIGH
from processing.normalize import normalize
from llm.verifier import verify_semantic_coverage

def find_missing_clauses(pdf_clauses, vectorstore):
    missing = []

    for clause in pdf_clauses:
        norm_clause = normalize(clause)

        results = vectorstore.similarity_search_with_score(
            norm_clause, k=1
        )

        if not results:
            missing.append({"pdf_clause": clause, "reason": "no_match"})
            continue

        best_doc, score = results[0]
        best_match_text = best_doc.page_content  # ✅ FIX
        similarity = 1 - score

        if similarity >= PDF_SIMILARITY_THRESHOLD:
            continue

        if BORDERLINE_LOW <= similarity <= BORDERLINE_HIGH:
            covered = verify_semantic_coverage(clause, best_match_text)
            if covered:
                continue

        missing.append({
            "pdf_clause": clause,
            "closest_site_clause": best_match_text,
            "similarity": round(similarity, 3)
        })

    return missing
