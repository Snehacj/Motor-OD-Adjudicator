def detect_claim_anomalies(
    calculation: dict,
    line_items: list[dict],
) -> dict:
    """
    Detect simple numerical anomalies in a claim.
    """

    findings = []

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

    final_payable = float(
        calculation.get(
            "final_payable",
            0,
        )
    )

    if total_claimed <= 0:

        findings.append(
            {
                "type": "INVALID_TOTAL",
                "risk": "HIGH",
                "reason": (
                    "Total claimed amount "
                    "must be greater than zero."
                ),
            }
        )

    if total_depreciation > total_claimed:

        findings.append(
            {
                "type": "INVALID_DEPRECIATION",
                "risk": "HIGH",
                "reason": (
                    "Depreciation exceeds "
                    "the total claimed amount."
                ),
            }
        )

    if final_payable < 0:

        findings.append(
            {
                "type": "NEGATIVE_PAYABLE",
                "risk": "HIGH",
                "reason": (
                    "Final payable amount "
                    "cannot be negative."
                ),
            }
        )

    for item in line_items:

        amount = float(
            item.get(
                "claimed_amount",
                0,
            )
        )

        if amount <= 0:

            findings.append(
                {
                    "type": "INVALID_LINE_ITEM",
                    "risk": "HIGH",
                    "part_name": item.get(
                        "part_name",
                        "Unknown",
                    ),
                    "reason": (
                        "Claimed amount must "
                        "be greater than zero."
                    ),
                }
            )

    return {
        "flagged": bool(findings),
        "risk": (
            "HIGH"
            if any(
                finding["risk"] == "HIGH"
                for finding in findings
            )
            else "LOW"
        ),
        "findings": findings,
    }