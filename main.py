import pandas as pd

from src.load_sources import load_sources, load_source_register
from src.retrieve_sources import retrieve_relevant_sources
from src.draft_memo import draft_tax_memo
from src.verify_claims import verify_claims_against_sources
from src.risk_flags import assign_risk_flags
from src.export_review_pack import export_review_pack


def main():
    questions = pd.read_csv("data/research_questions.csv")
    sources = load_sources("data/sources")
    source_register = load_source_register("data/source_register.csv")

    for _, question_row in questions.iterrows():
        selected_question = question_row.to_dict()
        question_id = selected_question["question_id"]
        question_text = selected_question["question"]

        print("=" * 80)
        print(f"Processing {question_id}")
        print(question_text)
        print()

        relevant_sources = retrieve_relevant_sources(
            question_text,
            sources,
            top_n=5
        )

        memo = draft_tax_memo(question_text, relevant_sources)

        claim_verification = verify_claims_against_sources(memo, sources)

        risk_flags = assign_risk_flags(claim_verification)

        output_path = f"outputs/{question_id}_tax_memo_review_pack_with_sources.xlsx"

        export_review_pack(
            question_row=selected_question,
            memo=memo,
            relevant_sources=relevant_sources,
            claim_verification=claim_verification,
            risk_flags=risk_flags,
            source_register=source_register,
            output_path=output_path
        )

        print(f"Exported: {output_path}")
        print()

    print("All research memos generated with source register.")


if __name__ == "__main__":
    main()