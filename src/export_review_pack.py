from pathlib import Path
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


def build_review_summary(claim_verification: pd.DataFrame) -> pd.DataFrame:
    total_claims = len(claim_verification)

    supported = len(
        claim_verification[
            claim_verification["verification_status"] == "SUPPORTED"
        ]
    )

    weak_support = len(
        claim_verification[
            claim_verification["verification_status"] == "WEAK SUPPORT"
        ]
    )

    unsupported = len(
        claim_verification[
            claim_verification["verification_status"] == "UNSUPPORTED"
        ]
    )

    if unsupported > 0:
        overall_status = "MANUAL REVIEW REQUIRED"
        reviewer_message = "One or more memo claims are unsupported by the approved source material."
    elif weak_support > 0:
        overall_status = "LIMITED REVIEW REQUIRED"
        reviewer_message = "Some memo claims have weak source support and should be reviewed."
    else:
        overall_status = "SOURCE SUPPORT APPEARS ADEQUATE"
        reviewer_message = "All extracted claims appear to have source support based on the MVP verification logic."

    summary_rows = [
        {"metric": "Total claims reviewed", "value": total_claims},
        {"metric": "Supported claims", "value": supported},
        {"metric": "Weakly supported claims", "value": weak_support},
        {"metric": "Unsupported claims", "value": unsupported},
        {"metric": "Overall review status", "value": overall_status},
        {"metric": "Reviewer message", "value": reviewer_message},
    ]

    return pd.DataFrame(summary_rows)


def format_worksheet(ws):
    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)

    supported_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    weak_fill = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
    unsupported_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")

    ws.freeze_panes = "A2"

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)

            if cell.value == "SUPPORTED":
                cell.fill = supported_fill
            elif cell.value == "WEAK SUPPORT":
                cell.fill = weak_fill
            elif cell.value == "UNSUPPORTED":
                cell.fill = unsupported_fill
            elif cell.value == "HIGH":
                cell.fill = unsupported_fill
                cell.font = Font(bold=True)
            elif cell.value == "MEDIUM":
                cell.fill = weak_fill
                cell.font = Font(bold=True)
            elif cell.value == "LOW":
                cell.fill = supported_fill
                cell.font = Font(bold=True)
            elif cell.value == "MANUAL REVIEW REQUIRED":
                cell.fill = unsupported_fill
                cell.font = Font(bold=True)
            elif cell.value == "LIMITED REVIEW REQUIRED":
                cell.fill = weak_fill
                cell.font = Font(bold=True)
            elif cell.value == "SOURCE SUPPORT APPEARS ADEQUATE":
                cell.fill = supported_fill
                cell.font = Font(bold=True)

    for column_cells in ws.columns:
        column_letter = get_column_letter(column_cells[0].column)
        max_length = 0

        for cell in column_cells:
            value = str(cell.value) if cell.value is not None else ""
            max_length = max(max_length, len(value))

        adjusted_width = min(max(max_length + 2, 15), 80)
        ws.column_dimensions[column_letter].width = adjusted_width


def export_review_pack(
    question_row: dict,
    memo: str,
    relevant_sources: pd.DataFrame,
    claim_verification: pd.DataFrame,
    risk_flags: pd.DataFrame,
    source_register: pd.DataFrame,
    output_path: str = "outputs/tax_memo_review_pack_with_sources.xlsx"
) -> None:
    """
    Exports a reviewer-ready Excel pack with source traceability.
    """
    Path("outputs").mkdir(exist_ok=True)

    memo_df = pd.DataFrame({
        "section": ["memo"],
        "content": [memo]
    })

    question_df = pd.DataFrame([question_row])
    review_summary = build_review_summary(claim_verification)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        # Source register is intentionally exported first for visibility.
        source_register.to_excel(writer, sheet_name="source_register", index=False)
        review_summary.to_excel(writer, sheet_name="review_summary", index=False)
        question_df.to_excel(writer, sheet_name="research_question", index=False)
        memo_df.to_excel(writer, sheet_name="draft_memo", index=False)
        relevant_sources.to_excel(writer, sheet_name="retrieved_sources", index=False)
        claim_verification.to_excel(writer, sheet_name="claim_verification", index=False)
        risk_flags.to_excel(writer, sheet_name="risk_flags", index=False)

        workbook = writer.book

        for worksheet in workbook.worksheets:
            format_worksheet(worksheet)

        workbook["source_register"].column_dimensions["A"].width = 35
        workbook["source_register"].column_dimensions["B"].width = 45
        workbook["source_register"].column_dimensions["C"].width = 30
        workbook["source_register"].column_dimensions["D"].width = 30
        workbook["source_register"].column_dimensions["E"].width = 80
        workbook["source_register"].column_dimensions["F"].width = 20

        workbook["draft_memo"].column_dimensions["A"].width = 20
        workbook["draft_memo"].column_dimensions["B"].width = 120

        workbook["retrieved_sources"].column_dimensions["C"].width = 90
        workbook["retrieved_sources"].column_dimensions["H"].width = 80

        workbook["claim_verification"].column_dimensions["B"].width = 90
        workbook["claim_verification"].column_dimensions["H"].width = 90

        workbook["risk_flags"].column_dimensions["B"].width = 90
        workbook["risk_flags"].column_dimensions["E"].width = 60
        workbook["risk_flags"].column_dimensions["F"].width = 60
        workbook["risk_flags"].column_dimensions["I"].width = 90