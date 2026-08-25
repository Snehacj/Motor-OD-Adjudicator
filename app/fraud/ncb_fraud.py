def detect_ncb_anomaly(
    ncb_percentage: int,
) -> dict:
    """
    Detect invalid or suspicious NCB values.
    """

    ncb = float(ncb_percentage)

    if ncb < 0 or ncb > 50:

        return {
            "risk": "HIGH",
            "flag": True,
            "reason": (
                f"NCB value {ncb}% is outside "
                "the expected 0%-50% range."
            ),
        }

    if ncb not in {
        0,
        20,
        25,
        35,
        45,
        50,
    }:

        return {
            "risk": "MEDIUM",
            "flag": True,
            "reason": (
                f"NCB value {ncb}% is unusual "
                "for the configured schedule."
            ),
        }

    return {
        "risk": "LOW",
        "flag": False,
        "reason": (
            f"NCB value {ncb}% is within "
            "the configured schedule."
        ),
    }