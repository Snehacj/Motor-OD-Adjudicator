from datetime import datetime


def analyze_claim_timing(
    accident_date: str | None = None,
    claim_date: str | None = None,
) -> dict:
    """
    Detect unusually long delays between accident
    and claim reporting.

    Dates must use YYYY-MM-DD format.
    """

    if not accident_date or not claim_date:

        return {
            "risk": "UNKNOWN",
            "flag": False,
            "delay_days": None,
            "reason": (
                "Accident date or claim date "
                "was not provided."
            ),
        }

    try:

        accident = datetime.strptime(
            accident_date,
            "%Y-%m-%d",
        )

        claim = datetime.strptime(
            claim_date,
            "%Y-%m-%d",
        )

    except ValueError:

        return {
            "risk": "HIGH",
            "flag": True,
            "delay_days": None,
            "reason": (
                "Invalid date format. "
                "Expected YYYY-MM-DD."
            ),
        }

    delay_days = (
        claim - accident
    ).days

    if delay_days < 0:

        return {
            "risk": "HIGH",
            "flag": True,
            "delay_days": delay_days,
            "reason": (
                "Claim date occurs before "
                "the accident date."
            ),
        }

    if delay_days > 30:

        return {
            "risk": "HIGH",
            "flag": True,
            "delay_days": delay_days,
            "reason": (
                "Claim was reported more "
                "than 30 days after the accident."
            ),
        }

    if delay_days > 7:

        return {
            "risk": "MEDIUM",
            "flag": True,
            "delay_days": delay_days,
            "reason": (
                "Claim was reported more "
                "than 7 days after the accident."
            ),
        }

    return {
        "risk": "LOW",
        "flag": False,
        "delay_days": delay_days,
        "reason": (
            "Claim was reported within "
            "7 days of the accident."
        ),
    }