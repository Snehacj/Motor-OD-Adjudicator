from app.privacy.anonymizer import PIIMasker


def main():

    print("=" * 60)
    print("PII REDACTION TEST")
    print("=" * 60)

    test_text = """
    Vehicle Registration: MH 02 AB 1234
    Driving Licence: DL-1420110012345
    Chassis Number: MA3EJKD1S00123456
    Engine Number: K12MN1234567
    Phone: 9876543210

    Accident:
    Vehicle hit a road divider on the front left corner.
    """

    masker = PIIMasker()

    result = masker.mask(test_text)

    print("\nOriginal Text:")
    print("-" * 60)
    print(test_text)

    print("\nMasked Text:")
    print("-" * 60)
    print(result["masked_text"])

    print("\nDetections:")
    print("-" * 60)

    for detection in result["detections"]:
        print(
            f"{detection['entity_type']}: "
            f"{detection['original']} "
            f"-> {detection['placeholder']}"
        )

    print("\nLocal De-anonymization Mapping:")
    print("-" * 60)

    for anonymized, original in result["mapping"].items():
        print(f"{anonymized} -> {original}")

    print("\nPII redaction test completed.")


if __name__ == "__main__":
    main()