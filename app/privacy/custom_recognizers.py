from presidio_analyzer import Pattern, PatternRecognizer


def create_indian_rc_recognizer():
    """
    Recognizer for Indian vehicle registration / RC numbers.

    Examples:
        MH 02 AB 1234
        DL 3C AB 9999
        KL 07 AB 1234
    """

    patterns = [
        Pattern(
            name="indian_rc_standard",
            regex=r"\b[A-Z]{2}\s?\d{1,2}\s?[A-Z]{1,3}\s?\d{4}\b",
            score=0.95,
        )
    ]

    return PatternRecognizer(
        supported_entity="INDIAN_RC",
        patterns=patterns,
    )


def create_indian_dl_recognizer():
    """
    Recognizer for Indian Driving Licence numbers.

    Example:
        DL-1420110012345
    """

    patterns = [
        Pattern(
            name="indian_dl",
            regex=r"\b[A-Z]{2}[- ]?\d{4}[- ]?\d{7,10}\b",
            score=0.95,
        )
    ]

    return PatternRecognizer(
        supported_entity="INDIAN_DL",
        patterns=patterns,
    )


def create_indian_vin_recognizer():
    """
    Recognizer for 17-character VIN / chassis numbers.
    """

    patterns = [
        Pattern(
            name="indian_vin",
            regex=r"\b[A-HJ-NPR-Z0-9]{17}\b",
            score=0.95,
        )
    ]

    return PatternRecognizer(
        supported_entity="INDIAN_VIN",
        patterns=patterns,
    )


def create_indian_engine_number_recognizer():
    """
    Recognizes engine numbers only when they appear after
    an explicit engine-number label.
    """

    patterns = [
        Pattern(
            name="indian_engine_number",
            regex=(
                r"(?i)"
                r"(?<=engine number: )"
                r"[A-Z0-9-]{6,20}"
            ),
            score=0.95,
        ),
        Pattern(
            name="indian_engine_number_short",
            regex=(
                r"(?i)"
                r"(?<=engine no: )"
                r"[A-Z0-9-]{6,20}"
            ),
            score=0.95,
        ),
    ]

    return PatternRecognizer(
        supported_entity="INDIAN_ENGINE_NUMBER",
        patterns=patterns,
        context=[
            "engine",
            "engine number",
            "engine no",
        ],
    )