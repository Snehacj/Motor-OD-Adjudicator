from app.claim.extractor import (
    extract_claim_data,
)


def main():

    print("=" * 60)
    print("CLAIM EXTRACTION TEST")
    print("=" * 60)

    text = """
    Claim ID: CLM-EXTRACT-001

    Vehicle age: 3.33 years
    Engine capacity: 1197cc

    Policy:
    Comprehensive Private Car Package Policy

    NCB: 35%
    Zero Depreciation: No

    Front Bumper: ₹4500
    Left Headlamp Assembly: ₹6000
    Front Left Fender: ₹8000
    Engine Sump Replacement: ₹12000
    Painting Labour: ₹4000
    """

    claim = extract_claim_data(
        text=text,
        claim_id="CLM-EXTRACT-001",
    )

    print("\nExtracted Claim")
    print("-" * 60)

    print(
        claim.model_dump_json(
            indent=2
        )
    )


if __name__ == "__main__":
    main()