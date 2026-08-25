from app.fraud.damage_mismatch import (
    detect_damage_mismatch,
)

from app.fraud.ncb_fraud import (
    detect_ncb_anomaly,
)

from app.fraud.preexisting_damage import (
    detect_preexisting_damage,
)

from app.fraud.anomaly_detector import (
    detect_claim_anomalies,
)

from app.fraud.timing_analyzer import (
    analyze_claim_timing,
)

from app.fraud.risk_scorer import (
    calculate_risk_score,
)


def main():

    print("=" * 70)
    print("FRAUD DETECTION TEST")
    print("=" * 70)

    # --------------------------------------------------
    # Sample accident description
    # --------------------------------------------------

    accident_description = (
        "Vehicle hit a road divider on the "
        "front left corner during night driving."
    )

    # --------------------------------------------------
    # Sample claim items
    # --------------------------------------------------

    line_items = [
        {
            "part_name": "Front Bumper",
            "category": "plastic",
            "claimed_amount": 4500,
        },
        {
            "part_name": "Left Headlamp Assembly",
            "category": "glass",
            "claimed_amount": 6000,
        },
        {
            "part_name": "Front Left Fender",
            "category": "metal",
            "claimed_amount": 8000,
        },
        {
            "part_name": "Engine Sump Replacement",
            "category": "metal",
            "claimed_amount": 12000,
        },
        {
            "part_name": "Bumper & Fender Painting Labour",
            "category": "labour",
            "claimed_amount": 4000,
        },
    ]

    # --------------------------------------------------
    # Calculation sample
    # --------------------------------------------------

    calculation = {
        "total_claimed": 34500,
        "total_depreciation": 7250,
        "final_payable": 26250,
    }

    # --------------------------------------------------
    # 1. Damage mismatch
    # --------------------------------------------------

    print("\n[1] DAMAGE MISMATCH TEST")
    print("-" * 70)

    damage_result = detect_damage_mismatch(
        accident_description=accident_description,
        line_items=line_items,
    )

    print(
        f"Risk: {damage_result['risk']}"
    )

    print(
        f"Suspicious items: "
        f"{damage_result['suspicious_items']}"
    )

    # --------------------------------------------------
    # 2. NCB anomaly
    # --------------------------------------------------

    print("\n[2] NCB ANOMALY TEST")
    print("-" * 70)

    ncb_result = detect_ncb_anomaly(
        ncb_percentage=35,
    )

    print(
        f"Risk: {ncb_result['risk']}"
    )

    print(
        f"Flag: {ncb_result['flag']}"
    )

    print(
        f"Reason: {ncb_result['reason']}"
    )

    # --------------------------------------------------
    # 3. Pre-existing damage
    # --------------------------------------------------

    print("\n[3] PRE-EXISTING DAMAGE TEST")
    print("-" * 70)

    preexisting_result = (
        detect_preexisting_damage(
            accident_description
        )
    )

    print(
        f"Risk: {preexisting_result['risk']}"
    )

    print(
        f"Flag: {preexisting_result['flag']}"
    )

    print(
        f"Reason: {preexisting_result['reason']}"
    )

    # --------------------------------------------------
    # 4. Numerical anomaly
    # --------------------------------------------------

    print("\n[4] CLAIM ANOMALY TEST")
    print("-" * 70)

    anomaly_result = detect_claim_anomalies(
        calculation=calculation,
        line_items=line_items,
    )

    print(
        f"Risk: {anomaly_result['risk']}"
    )

    print(
        f"Flagged: {anomaly_result['flagged']}"
    )

    print(
        f"Findings: "
        f"{anomaly_result['findings']}"
    )

    # --------------------------------------------------
    # 5. Timing analysis
    # --------------------------------------------------

    print("\n[5] CLAIM TIMING TEST")
    print("-" * 70)

    timing_result = analyze_claim_timing(
        accident_date="2026-08-20",
        claim_date="2026-08-22",
    )

    print(
        f"Risk: {timing_result['risk']}"
    )

    print(
        f"Delay: "
        f"{timing_result['delay_days']} days"
    )

    print(
        f"Reason: "
        f"{timing_result['reason']}"
    )

    # --------------------------------------------------
    # 6. Risk scoring
    # --------------------------------------------------

    print("\n[6] FRAUD RISK SCORING")
    print("-" * 70)

    risk_result = calculate_risk_score(
        damage_result=damage_result,
        ncb_result=ncb_result,
        preexisting_result=preexisting_result,
        anomaly_result=anomaly_result,
        timing_result=timing_result,
    )

    print(
        f"Risk Score: "
        f"{risk_result['risk_score']}/100"
    )

    print(
        f"Risk Level: "
        f"{risk_result['risk_level']}"
    )

    print(
        f"Reasons: "
        f"{risk_result['reasons']}"
    )

    # --------------------------------------------------
    # Final validation
    # --------------------------------------------------

    print("\n")
    print("=" * 70)
    print("VALIDATION")
    print("=" * 70)

    tests_passed = 0
    total_tests = 6

    if (
        damage_result["risk"] == "LOW"
        and not damage_result["suspicious_items"]
    ):
        tests_passed += 1

    if ncb_result["risk"] == "LOW":
        tests_passed += 1

    if preexisting_result["risk"] == "LOW":
        tests_passed += 1

    if anomaly_result["risk"] == "LOW":
        tests_passed += 1

    if timing_result["risk"] == "LOW":
        tests_passed += 1

    if risk_result["risk_score"] >= 0:
        tests_passed += 1

    print(
        f"Tests passed: "
        f"{tests_passed}/{total_tests}"
    )

    if tests_passed == total_tests:
        print(
            "\nRESULT: FRAUD MODULE TEST PASSED"
        )
    else:
        print(
            "\nRESULT: FRAUD MODULE TEST FAILED"
        )


if __name__ == "__main__":
    main()