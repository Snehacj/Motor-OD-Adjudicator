from app.guardrails.decision_guard import (
    apply_decision_guardrail,
)


def test_valid_calculation():
    calculation = {
        "total_claimed": 34500,
        "total_depreciation": 7250,
        "total_after_depreciation": 27250,
        "deductible": 1000,
        "final_payable": 26250,
    }

    result = apply_decision_guardrail(
        adjudication="Decision: REFER_TO_HUMAN",
        calculation=calculation,
        deductible_reconciliation={
            "policy_excess": 1000,
            "rag_deductible": 1000,
            "match": True,
        },
    )

    assert result["final_decision"] == "REFER_TO_HUMAN"
    assert result["guardrail_triggered"] is False


def test_invalid_arithmetic():
    calculation = {
        "total_claimed": 34500,
        "total_depreciation": 7250,
        "total_after_depreciation": 30000,
        "deductible": 1000,
        "final_payable": 29000,
    }

    result = apply_decision_guardrail(
        adjudication="Decision: APPROVE",
        calculation=calculation,
    )

    assert result["final_decision"] == "REFER_TO_HUMAN"
    assert result["guardrail_triggered"] is True


def test_deductible_mismatch():
    calculation = {
        "total_claimed": 34500,
        "total_depreciation": 7250,
        "total_after_depreciation": 27250,
        "deductible": 1000,
        "final_payable": 26250,
    }

    result = apply_decision_guardrail(
        adjudication="Decision: APPROVE",
        calculation=calculation,
        deductible_reconciliation={
            "policy_excess": 2000,
            "rag_deductible": 1000,
            "match": False,
        },
    )

    assert result["final_decision"] == "REFER_TO_HUMAN"
    assert result["guardrail_triggered"] is True


def test_unknown_decision():
    calculation = {
        "total_claimed": 34500,
        "total_depreciation": 7250,
        "total_after_depreciation": 27250,
        "deductible": 1000,
        "final_payable": 26250,
    }

    result = apply_decision_guardrail(
        adjudication="The claim requires further review.",
        calculation=calculation,
    )

    assert result["final_decision"] == "REFER_TO_HUMAN"


def test_negative_payable():
    calculation = {
        "total_claimed": 1000,
        "total_depreciation": 100,
        "total_after_depreciation": 900,
        "deductible": 2000,
        "final_payable": -1100,
    }

    result = apply_decision_guardrail(
        adjudication="Decision: APPROVE",
        calculation=calculation,
    )

    assert result["final_decision"] == "REFER_TO_HUMAN"


def main():
    print("=" * 70)
    print("DECISION GUARDRAIL TEST")
    print("=" * 70)

    tests = [
        ("Valid calculation", test_valid_calculation),
        ("Invalid arithmetic", test_invalid_arithmetic),
        ("Deductible mismatch", test_deductible_mismatch),
        ("Unknown decision", test_unknown_decision),
        ("Negative payable", test_negative_payable),
    ]

    passed = 0

    for name, test in tests:
        try:
            test()
            print(f"[PASS] {name}")
            passed += 1
        except AssertionError as error:
            print(f"[FAIL] {name}")
            print(f"       {error}")

    print("\n" + "=" * 70)
    print(f"VALIDATION: {passed}/{len(tests)} TESTS PASSED")
    print("=" * 70)

    if passed == len(tests):
        print("\nRESULT: DECISION GUARDRAIL TEST PASSED")
    else:
        print("\nRESULT: DECISION GUARDRAIL TEST FAILED")


if __name__ == "__main__":
    main()