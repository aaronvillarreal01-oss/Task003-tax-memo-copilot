import pandas as pd


def draft_tax_memo(question: str, relevant_sources: pd.DataFrame) -> str:
    cited_points = []

    for _, row in relevant_sources.iterrows():
        if row["score"] > 0:
            cited_points.append(
                f"- {row['text']} [Source: {row['source_file']} / {row['chunk_id']}]"
            )

    source_summary = "\n".join(cited_points) if cited_points else "- No directly relevant source extracts found."

    memo = f"""
# AI Tax Research Memo

## Research question

{question}

## Executive summary

Based on the approved source material reviewed, the answer depends on whether the relevant legal or tax conditions are satisfied and properly documented. The source material indicates that the taxpayer should connect the tax position to qualifying facts, supporting documentation, and the applicable technical requirements.

## Source-based analysis

{source_summary}

## Preliminary conclusion

A tax position may be supportable where the taxpayer can demonstrate that the factual conditions described in the source material are met. However, the conclusion should remain subject to detailed review of the taxpayer's facts, applicable legislation, administrative guidance, and any jurisdiction-specific implementation rules.

## Reviewer notes

- This memo is based only on the approved source documents loaded into the tool.
- Any claim without source support should be reviewed manually.
- This output is not a substitute for final tax advice.
"""
    return memo.strip()
