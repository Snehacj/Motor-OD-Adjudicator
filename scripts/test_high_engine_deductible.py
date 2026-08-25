from app.tools.schemas import ClaimLineItem
from app.tools.rag_calculator import RAGGroundedCalculator


def main():

    print("=" * 70)
    print("HIGH ENGINE CAPACITY DEDUCTIBLE TEST")
    print("=" * 70)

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

    print("\nVehicle:")
    print("Age: 3.33 years")
    print("Engine: 1600cc")
    print("Vehicle Type: private car")

    print("\nRunning calculation...")

    result = calculator.calculate(
        line_items=line_items,
        vehicle_age_years=3.33,
        engine_cc=1600,
        vehicle_type="private car",
        zero_depreciation_active=False,
    )

    print("\n" + "=" * 70)
    print("CALCULATION RESULT")
    print("=" * 70)

    print(
        f"\nTotal Claimed: "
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

    print("\n" + "=" * 70)
    print("VALIDATION")
    print("=" * 70)

    expected_deductible = 2000.0
    expected_after_depreciation = 27250.0
    expected_final_payable = 25250.0

    deductible_pass = (
        abs(
            result.deductible
            - expected_deductible
        ) < 0.01
    )

    after_dep_pass = (
        abs(
            result.total_after_depreciation
            - expected_after_depreciation
        ) < 0.01
    )

    final_payable_pass = (
        abs(
            result.final_payable
            - expected_final_payable
        ) < 0.01
    )

    print(
        f"\nDeductible test: "
        f"{'PASS' if deductible_pass else 'FAIL'}"
    )

    print(
        f"After depreciation test: "
        f"{'PASS' if after_dep_pass else 'FAIL'}"
    )

    print(
        f"Final payable test: "
        f"{'PASS' if final_payable_pass else 'FAIL'}"
    )

    if (
        deductible_pass
        and after_dep_pass
        and final_payable_pass
    ):
        print(
            "\nRESULT: HIGH ENGINE CAPACITY TEST PASSED"
        )
    else:
        print(
            "\nRESULT: HIGH ENGINE CAPACITY TEST FAILED"
        )


if __name__ == "__main__":
    main()