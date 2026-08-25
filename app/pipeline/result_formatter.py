def print_pipeline_result(result: dict):

    calculation = result["calculation"]

    print("\n")
    print("=" * 70)
    print("FINAL ADJUDICATION RESULT")
    print("=" * 70)

    print(
        f"\nClaim ID: "
        f"{result['claim_id']}"
    )

    print(
        f"\nTotal Claimed: "
        f"₹{calculation['total_claimed']:.2f}"
    )

    print(
        f"Total Depreciation: "
        f"₹{calculation['total_depreciation']:.2f}"
    )

    print(
        f"After Depreciation: "
        f"₹{calculation['total_after_depreciation']:.2f}"
    )

    print(
        f"Deductible: "
        f"₹{calculation['deductible']:.2f}"
    )

    print(
        f"Final Payable: "
        f"₹{calculation['final_payable']:.2f}"
    )

    # --------------------------------------------------
    # FRAUD RISK ASSESSMENT
    # --------------------------------------------------

    fraud = result.get(
        "fraud",
        {},
    )

    if fraud:

        print("\n")
        print("-" * 70)
        print("FRAUD RISK ASSESSMENT")
        print("-" * 70)

        risk_score = fraud.get(
            "risk_score",
            {},
        )

        print(
            f"\nRisk Score: "
            f"{risk_score.get('risk_score', 0)}/100"
        )

        print(
            f"Risk Level: "
            f"{risk_score.get('risk_level', 'UNKNOWN')}"
        )

        print("\nDamage Mismatch:")

        damage = fraud.get(
            "damage_mismatch",
            {},
        )

        print(
            f"  Risk: "
            f"{damage.get('risk', 'UNKNOWN')}"
        )

        suspicious = damage.get(
            "suspicious_items",
            [],
        )

        if suspicious:

            print(
                f"  Suspicious Items: "
                f"{suspicious}"
            )

        print("\nNCB Anomaly:")

        ncb = fraud.get(
            "ncb_anomaly",
            {},
        )

        print(
            f"  Risk: "
            f"{ncb.get('risk', 'UNKNOWN')}"
        )

        print(
            f"  Flag: "
            f"{ncb.get('flag', False)}"
        )

        print("\nPre-existing Damage:")

        preexisting = fraud.get(
            "preexisting_damage",
            {},
        )

        print(
            f"  Risk: "
            f"{preexisting.get('risk', 'UNKNOWN')}"
        )

        print(
            f"  Flag: "
            f"{preexisting.get('flag', False)}"
        )

        print("\nClaim Anomaly:")

        anomaly = fraud.get(
            "claim_anomaly",
            {},
        )

        print(
            f"  Risk: "
            f"{anomaly.get('risk', 'UNKNOWN')}"
        )

        print(
            f"  Flagged: "
            f"{anomaly.get('flagged', False)}"
        )

        print("\nClaim Timing:")

        timing = fraud.get(
            "claim_timing",
            {},
        )

        print(
            f"  Risk: "
            f"{timing.get('risk', 'UNKNOWN')}"
        )

        print(
            f"  Delay: "
            f"{timing.get('delay_days')}"
        )

        reasons = risk_score.get(
            "reasons",
            [],
        )

        print("\nRisk Reasons:")

        if reasons:

            for reason in reasons:
                print(
                    f"  - {reason}"
                )

        else:

            print(
                "  None"
            )

    # --------------------------------------------------
    # DEDUCTIBLE RECONCILIATION
    # --------------------------------------------------

    reconciliation = result.get(
        "deductible_reconciliation",
        {},
    )

    if reconciliation:

        print("\n")
        print("-" * 70)
        print("DEDUCTIBLE RECONCILIATION")
        print("-" * 70)

        print(
            f"\nPolicy Excess: "
            f"₹{reconciliation.get('policy_excess', 0):.2f}"
        )

        print(
            f"RAG Deductible: "
            f"₹{reconciliation.get('rag_deductible', 0):.2f}"
        )

        print(
            f"Match: "
            f"{reconciliation.get('match', False)}"
        )

    # --------------------------------------------------
    # GROQ ADJUDICATION
    # --------------------------------------------------

    print("\n")
    print("-" * 70)
    print("GROQ ADJUDICATION")
    print("-" * 70)

    print(
        result["adjudication"]
    )

    print("\n")
    print("=" * 70)