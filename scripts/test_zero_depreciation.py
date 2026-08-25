from app.tools.schemas import ClaimLineItem
from app.tools.rag_calculator import RAGGroundedCalculator


def print_result(title, result):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    for item in result.line_items:
        print(
            f"\n{item.part_name}"
            f"\n  Category: {item.category}"
            f"\n  Claimed: ₹{item.claimed_amount:.2f}"
            f"\n  Depreciation: {item.depreciation_rate * 100:.2f}%"
            f"\n  Depreciation Amount: ₹{item.depreciation_amount:.2f}"
            f"\n  Payable: ₹{item.amount_after_depreciation:.2f}"
        )

    print("\n" + "-" * 70)
    print(f"Total Claimed: ₹{result.total_claimed:.2f}")
    print(f"Total Depreciation: ₹{result.total_depreciation:.2f}")
    print(
        f"After Depreciation: "
        f"₹{result.total_after_depreciation:.2f}"
    )
    print(f"Deductible: ₹{result.deductible:.2f}")
    print(f"Final Payable: ₹{result.final_payable:.2f}")


def main():

    print("=" * 70)
    print("ZERO-DEPRECIATION ADD-ON TEST")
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

    # --------------------------------------------------
    # TEST 1: Zero depreciation OFF
    # --------------------------------------------------

    print("\n[1] Testing Zero Depreciation = FALSE")

    normal_result = calculator.calculate(
        line_items=line_items,
        vehicle_age_years=3.33,
        engine_cc=1197,
        vehicle_type="private car",
        zero_depreciation_active=False,
    )

    print_result(
        "ZERO DEPRECIATION OFF",
        normal_result,
    )

    # --------------------------------------------------
    # TEST 2: Zero depreciation ON
    # --------------------------------------------------

    print("\n[2] Testing Zero Depreciation = TRUE")

    zero_dep_result = calculator.calculate(
        line_items=line_items,
        vehicle_age_years=3.33,
        engine_cc=1197,
        vehicle_type="private car",
        zero_depreciation_active=True,
    )

    print_result(
        "ZERO DEPRECIATION ON",
        zero_dep_result,
    )

    # --------------------------------------------------
    # VALIDATION
    # --------------------------------------------------

    print("\n" + "=" * 70)
    print("VALIDATION")
    print("=" * 70)

    expected_normal_depreciation = 7250.0
    expected_normal_payable = 26250.0

    expected_zero_depreciation = 0.0
    expected_zero_payable = 33500.0

    normal_pass = (
        abs(
            normal_result.total_depreciation
            - expected_normal_depreciation
        ) < 0.01
        and
        abs(
            normal_result.final_payable
            - expected_normal_payable
        ) < 0.01
    )

    zero_dep_pass = (
        abs(
            zero_dep_result.total_depreciation
            - expected_zero_depreciation
        ) < 0.01
        and
        abs(
            zero_dep_result.final_payable
            - expected_zero_payable
        ) < 0.01
    )

    print(
        f"\nNormal depreciation test: "
        f"{'PASS' if normal_pass else 'FAIL'}"
    )

    print(
        f"Zero depreciation test: "
        f"{'PASS' if zero_dep_pass else 'FAIL'}"
    )

    if normal_pass and zero_dep_pass:
        print(
            "\nRESULT: ZERO-DEPRECIATION TEST PASSED"
        )
    else:
        print(
            "\nRESULT: ZERO-DEPRECIATION TEST FAILED"
        )


if __name__ == "__main__":
    main()