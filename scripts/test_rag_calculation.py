from app.tools.schemas import ClaimLineItem
from app.tools.rag_calculator import (
    RAGGroundedCalculator,
)


def main():

    print("=" * 60)
    print("RAG-GROUNDED CLAIM CALCULATION TEST")
    print("=" * 60)

    line_items = [
        ClaimLineItem(
            part_name="Front Bumper",
            category="plastic",
            claimed_amount=4500,
        ),
        ClaimLineItem(
            part_name="Left Headlamp Assembly",
            category="glass",
            claimed_amount=6000,
        ),
        ClaimLineItem(
            part_name="Front Left Fender",
            category="metal",
            claimed_amount=8000,
        ),
        ClaimLineItem(
            part_name="Engine Sump Replacement",
            category="metal",
            claimed_amount=12000,
        ),
        ClaimLineItem(
            part_name="Painting Labour",
            category="labour",
            claimed_amount=4000,
        ),
    ]

    calculator = RAGGroundedCalculator()

    result = calculator.calculate(
        line_items=line_items,
        vehicle_age_years=3.33,
        engine_cc=1197,
        vehicle_type="private car",
        zero_depreciation_active=False,
    )

    print("\nCALCULATION RESULTS")
    print("-" * 60)

    for item in result.line_items:

        print(
            f"\n{item.part_name}"
        )

        print(
            f"Category: {item.category}"
        )

        print(
            f"Claimed: ₹{item.claimed_amount:.2f}"
        )

        print(
            f"Depreciation: "
            f"{item.depreciation_rate * 100:.2f}%"
        )

        print(
            f"Depreciation amount: "
            f"₹{item.depreciation_amount:.2f}"
        )

        print(
            f"Payable: "
            f"₹{item.payable_before_deductible:.2f}"
        )

    print("\n" + "=" * 60)
    print("FINAL SUMMARY")
    print("=" * 60)

    print(
        f"Total Claimed: "
        f"₹{result.total_claimed:.2f}"
    )

    print(
        f"Total Depreciation: "
        f"₹{result.total_depreciation:.2f}"
    )

    print(
        f"After Depreciation: "
        f"₹{result.total_after_depreciation:.2f}"
    )

    print(
        f"Deductible: "
        f"₹{result.deductible:.2f}"
    )

    print(
        f"Final Payable: "
        f"₹{result.final_payable:.2f}"
    )
    print("\n" + "=" * 60)
    print("EVIDENCE")
    print("=" * 60)

    for item in result.line_items:

        print(f"\n{item.part_name}")
        print("-" * 40)

        for evidence in item.evidence:

            print(
                f"Source: {evidence.source}"
            )

            print(
                f"Type: {evidence.document_type}"
            )

            print(
                f"Evidence:\n{evidence.text}"
            )

        print("\nDEDUCTIBLE EVIDENCE")
        print("-" * 40)

        for evidence in result.deductible_evidence:

            print(
                f"Source: {evidence.source}"
            )

            print(
                f"Type: {evidence.document_type}"
            )

            print(
                f"Evidence:\n{evidence.text}"
            )

    print("\nRAG-grounded calculation test completed.")


if __name__ == "__main__":
    main()