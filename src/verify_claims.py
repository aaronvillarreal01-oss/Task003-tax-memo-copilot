import re
import pandas as pd
from src.retrieve_sources import tokenize


def extract_claims(memo: str) -> list:
    sentences = re.split(r"(?<=[.!?])\s+", memo)
    claims = []

    for sentence in sentences:
        clean = sentence.strip()
        if len(clean) > 60 and not clean.startswith("#"):
            claims.append(clean)

    return claims


def verify_claims_against_sources(memo: str, sources: pd.DataFrame) -> pd.DataFrame:
    claims = extract_claims(memo)
    rows = []

    for idx, claim in enumerate(claims, start=1):
        claim_tokens = tokenize(claim)

        best_score = 0
        best_source = None
        best_chunk = None
        best_text = None
        best_terms = set()

        for _, source in sources.iterrows():
            source_tokens = tokenize(source["text"])
            overlap = claim_tokens.intersection(source_tokens)
            score = len(overlap)

            if score > best_score:
                best_score = score
                best_source = source["source_file"]
                best_chunk = source["chunk_id"]
                best_text = source["text"]
                best_terms = overlap

        if best_score >= 5:
            status = "SUPPORTED"
        elif best_score >= 2:
            status = "WEAK SUPPORT"
        else:
            status = "UNSUPPORTED"

        rows.append({
            "claim_id": f"CLM{idx:03d}",
            "claim": claim,
            "verification_status": status,
            "support_score": best_score,
            "best_source_file": best_source,
            "best_chunk_id": best_chunk,
            "matched_terms": ", ".join(sorted(best_terms)),
            "supporting_extract": best_text
        })

    return pd.DataFrame(rows)
