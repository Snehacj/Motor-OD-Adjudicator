from presidio_analyzer import AnalyzerEngine, RecognizerRegistry

from app.privacy.custom_recognizers import (
    create_indian_rc_recognizer,
    create_indian_dl_recognizer,
    create_indian_vin_recognizer,
    create_indian_engine_number_recognizer,
)


SUPPORTED_ENTITIES = [
    "INDIAN_RC",
    "INDIAN_DL",
    "INDIAN_VIN",
    "INDIAN_ENGINE_NUMBER",
    "PHONE_NUMBER",
    "EMAIL_ADDRESS",
]


def create_analyzer() -> AnalyzerEngine:
    """
    Create the Presidio Analyzer with the project's
    required privacy recognizers.
    """

    registry = RecognizerRegistry()

    # Load standard Presidio recognizers.
    registry.load_predefined_recognizers()

    # Add project-specific Indian recognizers.
    registry.add_recognizer(
        create_indian_rc_recognizer()
    )

    registry.add_recognizer(
        create_indian_dl_recognizer()
    )

    registry.add_recognizer(
        create_indian_vin_recognizer()
    )

    registry.add_recognizer(
        create_indian_engine_number_recognizer()
    )

    return AnalyzerEngine(
        registry=registry,
        supported_languages=["en"],
    )