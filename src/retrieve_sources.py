import pandas as pd
import re


def tokenize(text: str) -> set:
    words = re.findall(r"[a-zA-Z]{3,}", text.lower())
    stopwords = {
        "the", "and", "for", "that", "with", "from", "this", "are",
        "may", "should", "into", "each", "where", "what", "when",
        "can", "does", "under", "only", "than", "then"
    }
    return set(words) - stopwords


def retrieve_relevant_sources(question: str, sources: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    question_tokens = tokenize(question)
    scored_rows = []

    for _, row in sources.iterrows():
        source_tokens = tokenize(row["text"])
        overlap = question_tokens.intersection(source_tokens)
        score = len(overlap)

        scored_rows.append({
            **row.to_dict(),
            "score": score,
            "matched_terms": ", ".join(sorted(overlap))
        })

    results = pd.DataFrame(scored_rows)
    results = results.sort_values(by="score", ascending=False)
    return results.head(top_n)
