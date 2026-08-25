def calculate_risk_score(
    damage_result: dict,
    ncb_result: dict,
    preexisting_result: dict,
    anomaly_result: dict,
    timing_result: dict,
) -> dict:
    """
    Combine fraud signals into an explainable
    deterministic risk score.
    """

    score = 0
    reasons = []

    risk_weights = {
        "LOW": 0,
        "MEDIUM": 15,
        "HIGH": 30,
        "UNKNOWN": 0,
    }

    checks = [
        (
            "Damage mismatch",
            damage_result.get(
                "risk",
                "LOW",
            ),
        ),
        (
            "NCB anomaly",
            ncb_result.get(
                "risk",
                "LOW",
            ),
        ),
        (
            "Pre-existing damage",
            preexisting_result.get(
                "risk",
                "LOW",
            ),
        ),
        (
            "Claim anomaly",
            anomaly_result.get(
                "risk",
                "LOW",
            ),
        ),
        (
            "Claim timing",
            timing_result.get(
                "risk",
                "LOW",
            ),
        ),
    ]

    for name, risk in checks:

        score += risk_weights.get(
            risk,
            0,
        )

        if risk in {
            "MEDIUM",
            "HIGH",
        }:

            reasons.append(
                f"{name}: {risk}"
            )

    score = min(
        score,
        100,
    )

    if score >= 60:
        overall_risk = "HIGH"

    elif score >= 30:
        overall_risk = "MEDIUM"

    else:
        overall_risk = "LOW"

    return {
        "risk_score": score,
        "risk_level": overall_risk,
        "reasons": reasons,
    }