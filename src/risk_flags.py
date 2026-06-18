import pandas as pd


def assign_risk_flags(claim_verification: pd.DataFrame) -> pd.DataFrame:
    """
    Assigns tax review risk flags based on claim verification status.
    """

    rows = []

    for _, row in claim_verification.iterrows():
        status = row["verification_status"]
        claim = row["claim"]

        if status == "UNSUPPORTED":
            risk_level = "HIGH"
            risk_reason = "Claim is not supported by the approved source material."
            reviewer_action = "Reviewer should validate the claim manually before relying on the memo."

        elif status == "WEAK SUPPORT":
            risk_level = "MEDIUM"
            risk_reason = "Claim has limited source overlap and may require additional support."
            reviewer_action = "Reviewer should check whether the cited extract is sufficient."

        else:
            risk_level = "LOW"
            risk_reason = "Claim appears to be supported by approved source material."
            reviewer_action = "Reviewer may perform standard review."

        rows.append({
            "claim_id": row["claim_id"],
            "claim": claim,
            "verification_status": status,
            "risk_level": risk_level,
            "risk_reason": risk_reason,
            "reviewer_action": reviewer_action,
            "best_source_file": row["best_source_file"],
            "best_chunk_id": row["best_chunk_id"],
            "supporting_extract": row["supporting_extract"]
        })

    return pd.DataFrame(rows)