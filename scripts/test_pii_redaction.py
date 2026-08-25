from app.privacy.anonymizer import PIIMasker


def main():

    print("=" * 70)
    print("PII REDACTION TEST")
    print("=" * 70)

    text = """
    Claimant Name: Rahul Kumar
    Vehicle Registration: KL07AB1234
    Driving Licence: KL-0720230012345
    Vehicle VIN: MAT123456789ABCD1
    Engine Number: ENG123456789
    Phone: +91 9876543210
    Email: rahul.kumar@example.com

    Claim relates to accidental damage to the front bumper.
    """

    print("\nORIGINAL TEXT")
    print("-" * 70)
    print(text)

    masker = PIIMasker()

    result = masker.mask(text)

    print("\nMASKED TEXT")
    print("-" * 70)
    print(result["masked_text"])

    print("\nDETECTIONS")
    print("-" * 70)

    for detection in result["detections"]:
        print(
            f"Entity: {detection['entity_type']}"
        )
        print(
            f"Original: {detection['original']}"
        )
        print(
            f"Placeholder: {detection['placeholder']}"
        )
        print(
            f"Score: {detection['score']:.4f}"
        )
        print("-" * 40)

    print(
        f"\nTotal detections: "
        f"{len(result['detections'])}"
    )

    print("\nMAPPING")
    print("-" * 70)

    for original, placeholder in result["mapping"].items():
        print(
            f"{original} -> {placeholder}"
        )

    print("\n" + "=" * 70)
    print("VALIDATION")
    print("=" * 70)

    masked_text = result["masked_text"]

    sensitive_values = [
        "KL07AB1234",
        "KL-0720230012345",
        "MAT123456789ABCD1",
        "ENG123456789",
        "+91 9876543210",
        "rahul.kumar@example.com",
    ]

    leaked_values = [
        value
        for value in sensitive_values
        if value in masked_text
    ]

    detection_count = len(result["detections"])

    no_sensitive_leak = len(leaked_values) == 0

    enough_detections = detection_count >= 1

    print(
        f"\nDetection test: "
        f"{'PASS' if enough_detections else 'FAIL'}"
    )

    print(
        f"Sensitive data masking test: "
        f"{'PASS' if no_sensitive_leak else 'FAIL'}"
    )

    if leaked_values:
        print(
            "\nWARNING: Sensitive values still visible:"
        )

        for value in leaked_values:
            print(f"  - {value}")

    if enough_detections and no_sensitive_leak:
        print(
            "\nRESULT: PII REDACTION TEST PASSED"
        )
    else:
        print(
            "\nRESULT: PII REDACTION TEST FAILED"
        )


if __name__ == "__main__":
    main()