from app.memory.claim_memory import ClaimMemory
from app.memory.memory_formatter import format_claim_memory


CLAIM_ID = "CLM-TEST-001"


def main():

    print("=" * 60)
    print("MEM0 CLAIM MEMORY TEST")
    print("=" * 60)

    # --------------------------------------------------
    # Create safe claim facts
    # --------------------------------------------------

    facts = format_claim_memory(
    vehicle_age="3 years 4 months",
    engine_cc=1197,
    policy_type="Comprehensive Private Car Package Policy",
    zero_depreciation=False,
    ncb_percentage=35,
    )

    print("\nFacts being stored:")
    print("-" * 60)

    for fact in facts:
        print(fact)

    # --------------------------------------------------
    # Connect to Mem0
    # --------------------------------------------------

    memory = ClaimMemory()

    # --------------------------------------------------
    # Store facts
    # --------------------------------------------------

    print("\nStoring claim facts...")

    add_result = memory.add_claim_facts(
        claim_id=CLAIM_ID,
        facts=facts,
    )

    print("Memory storage request completed.")
    print(f"Response: {add_result}")

    # --------------------------------------------------
    # Search memory
    # --------------------------------------------------

    query = (
        "What is the vehicle age and engine capacity "
        "for this claim?"
    )

    print("\nSearching memory:")
    print(query)

    results = memory.search_claim(
        claim_id=CLAIM_ID,
        query=query,
        limit=5,
    )

    print("\nRetrieved memories:")
    print("-" * 60)

    print(results)

    print("\nMem0 claim memory test completed.")


if __name__ == "__main__":
    main()