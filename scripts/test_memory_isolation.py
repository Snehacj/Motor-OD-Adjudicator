from app.memory.claim_memory import ClaimMemory


def main():

    print("=" * 60)
    print("MEM0 CLAIM ISOLATION TEST")
    print("=" * 60)

    memory = ClaimMemory()

    claim_1 = "CLM-TEST-001"
    claim_2 = "CLM-TEST-002"

    # --------------------------------------------------
    # Store a fact for Claim 2
    # --------------------------------------------------

    print("\nStoring Claim 2 memory...")

    memory.add_claim_facts(
        claim_id=claim_2,
        facts=[
            "Vehicle age: 7 years",
            "Engine capacity: 1498cc",
            "Policy type: Comprehensive Private Car Package Policy",
        ],
    )

    print("Claim 2 memory stored.")

    # --------------------------------------------------
    # Search Claim 1
    # --------------------------------------------------

    print("\nSearching Claim 1...")

    results_1 = memory.search_claim(
        claim_id=claim_1,
        query="What is the vehicle age?",
        limit=10,
    )

    print("\nClaim 1 results:")
    print("-" * 60)
    print(results_1)

    # --------------------------------------------------
    # Search Claim 2
    # --------------------------------------------------

    print("\nSearching Claim 2...")

    results_2 = memory.search_claim(
        claim_id=claim_2,
        query="What is the vehicle age?",
        limit=10,
    )

    print("\nClaim 2 results:")
    print("-" * 60)
    print(results_2)

    print("\nClaim isolation test completed.")


if __name__ == "__main__":
    main()