from app.rag.policy_verifier import PolicyVerifier


def print_results(title, results):

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    if not results:
        print("No results found.")
        return

    for index, result in enumerate(
        results,
        start=1,
    ):

        print(f"\nResult {index}")
        print("-" * 40)

        print(
            f"Source: {result['file_name']}"
        )

        print(
            f"Document Type: "
            f"{result['document_type']}"
        )

        print(
            f"Score: {result['score']:.4f}"
        )

        print(
            f"Text:\n{result['text']}"
        )


def main():

    print("=" * 60)
    print("TYPE-AWARE IMT / POLICY RAG TEST")
    print("=" * 60)

    verifier = PolicyVerifier()

    # --------------------------------------------------
    # IMT TEST
    # --------------------------------------------------

    results = verifier.verify_imt(
        vehicle_age="3 years",
        part_category="metal",
    )

    print_results(
        "IMT DEPRECIATION TEST",
        results,
    )

    # --------------------------------------------------
    # ADD-ON TEST
    # --------------------------------------------------

    results = verifier.verify_addon(
        addon_name="Zero Depreciation",
    )

    print_results(
        "ZERO DEPRECIATION ADD-ON TEST",
        results,
    )

    # --------------------------------------------------
    # DEDUCTIBLE TEST
    # --------------------------------------------------

    results = verifier.verify_deductible(
        engine_cc=1197,
        vehicle_type="private car",
    )

    print_results(
        "DEDUCTIBLE TEST",
        results,
    )


if __name__ == "__main__":
    main()