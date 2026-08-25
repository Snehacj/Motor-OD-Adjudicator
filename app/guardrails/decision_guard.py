from typing import Any


VALID_DECISIONS = {
    "APPROVE",
    "REFER_TO_HUMAN",
    "REJECT",
}


def extract_decision(adjudication: str) -> str:
    """
    Extract the decision stated by the adjudication agent.
    """

    text = (
        adjudication or ""
    ).upper()

    if "REFER_TO_HUMAN" in text:
        return "REFER_TO_HUMAN"

    if "APPROVE" in text:
        return "APPROVE"

    if "REJECT" in text:
        return "REJECT"

    return "UNKNOWN"


def apply_decision_guardrail(
    adjudication: str,
    calculation: dict,
    fraud_result: dict | None = None,
    deductible_reconciliation: dict | None = None,
) -> dict:
    """
    Validate an LLM adjudication against deterministic
    calculation and fraud/consistency signals.

    The LLM cannot change deterministic monetary values.
    """

    original_decision = extract_decision(
        adjudication
    )

    reasons = []

    final_decision = original_decision

    # --------------------------------------------------
    # 1. Unknown LLM decision
    # --------------------------------------------------

    if original_decision == "UNKNOWN":

        final_decision = "REFER_TO_HUMAN"

        reasons.append(
            "Adjudication agent did not provide "
            "a valid final decision."
        )

    # --------------------------------------------------
    # 2. Validate calculation
    # --------------------------------------------------

    total_claimed = float(
        calculation.get(
            "total_claimed",
            0,
        )
    )

    total_depreciation = float(
        calculation.get(
            "total_depreciation",
            0,
        )
    )

    total_after_depreciation = float(
        calculation.get(
            "total_after_depreciation",
            0,
        )
    )

    deductible = float(
        calculation.get(
            "deductible",
            0,
        )
    )

    final_payable = float(
        calculation.get(
            "final_payable",
            0,
        )
    )

    # Invalid monetary values
    if total_claimed < 0:
        final_decision = "REFER_TO_HUMAN"

        reasons.append(
            "Total claimed amount is negative."
        )

    if total_depreciation < 0:
        final_decision = "REFER_TO_HUMAN"

        reasons.append(
            "Depreciation amount is negative."
        )

    if deductible < 0:
        final_decision = "REFER_TO_HUMAN"

        reasons.append(
            "Deductible amount is negative."
        )

    if final_payable < 0:
        final_decision = "REFER_TO_HUMAN"

        reasons.append(
            "Final payable amount is negative."
        )

    # --------------------------------------------------
    # 3. Validate deterministic arithmetic
    # --------------------------------------------------

    expected_after_depreciation = (
        total_claimed
        - total_depreciation
    )

    if abs(
        expected_after_depreciation
        - total_after_depreciation
    ) > 0.01:

        final_decision = "REFER_TO_HUMAN"

        reasons.append(
            "Deterministic calculation contains "
            "an inconsistent after-depreciation amount."
        )

    expected_final_payable = max(
        total_after_depreciation
        - deductible,
        0.0,
    )

    if abs(
        expected_final_payable
        - final_payable
    ) > 0.01:

        final_decision = "REFER_TO_HUMAN"

        reasons.append(
            "Deterministic calculation contains "
            "an inconsistent final payable amount."
        )

    # --------------------------------------------------
    # 4. Deductible reconciliation
    # --------------------------------------------------

    if deductible_reconciliation:

        if not deductible_reconciliation.get(
            "match",
            True,
        ):

            final_decision = "REFER_TO_HUMAN"

            reasons.append(
                "Policy excess does not match "
                "the RAG deductible."
            )

    # --------------------------------------------------
    # 5. Fraud risk escalation
    # --------------------------------------------------

    if fraud_result:

        risk_score = fraud_result.get(
            "risk_score",
            {},
        )

        risk_level = (
            risk_score.get(
                "risk_level",
                "LOW",
            )
        )

        if risk_level == "HIGH":

            final_decision = "REFER_TO_HUMAN"

            reasons.append(
                "Fraud risk level is HIGH."
            )

    # --------------------------------------------------
    # 6. Return guardrail result
    # --------------------------------------------------

    return {
        "original_decision": original_decision,
        "final_decision": final_decision,
        "guardrail_triggered": (
            final_decision
            != original_decision
        ),
        "reasons": reasons,
        "deterministic_values": {
            "total_claimed": total_claimed,
            "total_depreciation": (
                total_depreciation
            ),
            "total_after_depreciation": (
                total_after_depreciation
            ),
            "deductible": deductible,
            "final_payable": final_payable,
        },
    }