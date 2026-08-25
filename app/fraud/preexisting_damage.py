def detect_preexisting_damage(
    accident_description: str,
) -> dict:
    """
    Detect explicit indications that damage
    existed before the reported accident.
    """

    text = (
        accident_description or ""
    ).lower()

    indicators = [
        "pre-existing",
        "preexisting",
        "previous damage",
        "old damage",
        "existing damage",
        "prior damage",
        "earlier damage",
        "already damaged",
        "previous accident",
        "prior accident",
    ]

    matched = [
        phrase
        for phrase in indicators
        if phrase in text
    ]

    if matched:

        return {
            "risk": "HIGH",
            "flag": True,
            "indicators": matched,
            "reason": (
                "Accident description contains "
                "an indication of pre-existing "
                "or previous damage."
            ),
        }

    return {
        "risk": "LOW",
        "flag": False,
        "indicators": [],
        "reason": (
            "No explicit pre-existing damage "
            "indicator was detected."
        ),
    }