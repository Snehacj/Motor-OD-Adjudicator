from app.agents.adjudicator_agent import (
    AdjudicatorAgent,
)

from app.memory.claim_memory import ClaimMemory

from app.tools.schemas import (
    ClaimLineItem,
)

from app.tools.rag_calculator import (
    RAGGroundedCalculator,
)


CLAIM_ID = "CLM-AGENT-001"


def main():

    print("=" * 60)
    print("GROQ ADJUDICATOR AGENT TEST")
    print("=" * 60)

    # --------------------------------------------------
    # Claim data
    # --------------------------------------------------

    vehicle_age_years = 3.33
    engine_cc = 1197
    vehicle_type = "private car"

    policy_type = (
        "Comprehensive Private Car Package Policy"
    )

    ncb_percentage = 35

    zero_depreciation_active = False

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

    # --------------------------------------------------
    # Calculation
    # --------------------------------------------------

    print("\nRunning deterministic calculator...")

    calculator = RAGGroundedCalculator()

    calculation = calculator.calculate(
        line_items=line_items,
        vehicle_age_years=vehicle_age_years,
        engine_cc=engine_cc,
        vehicle_type=vehicle_type,
        zero_depreciation_active=(
            zero_depreciation_active
        ),
    )

    print(
        f"Final payable: "
        f"₹{calculation.final_payable:.2f}"
    )

    # --------------------------------------------------
    # Claim memory
    # --------------------------------------------------
    print("\nStoring claim memory...")

    memory = ClaimMemory()

    memory.add_claim_facts(
        claim_id=CLAIM_ID,
        facts=[
            "Vehicle age: 3 years 4 months",
            "Engine capacity: 1197cc",
            "Policy type: Comprehensive Private Car Package Policy",
            "Zero depreciation coverage: not active",
            "NCB: 35%",
        ],
    )

    print("Claim memory stored.")

    print("\nRetrieving claim memory...")

    memory_results = memory.search_claim(
        claim_id=CLAIM_ID,
        query="vehicle policy NCB claim information",
        limit=5,
    )

    claim_memory = memory_results.get(
        "results",
        [],
    )

    print(
        f"Memories retrieved: "
        f"{len(claim_memory)}"
    )
    # --------------------------------------------------
    # Groq agent
    # --------------------------------------------------

    print("\nCalling Groq adjudicator agent...")

    agent = AdjudicatorAgent()

    decision = agent.assess(
        claim_id=CLAIM_ID,
        vehicle_age_years=vehicle_age_years,
        engine_cc=engine_cc,
        vehicle_type=vehicle_type,
        policy_type=policy_type,
        ncb_percentage=ncb_percentage,
        zero_depreciation_active=(
            zero_depreciation_active
        ),
        claim_line_items=[
            item.model_dump()
            for item in line_items
        ],
        claim_memory=claim_memory,
        calculation_result=(
            calculation.model_dump()
        ),
    )

    print("\n" + "=" * 60)
    print("ADJUDICATION RESULT")
    print("=" * 60)

    print(decision)


if __name__ == "__main__":
    main()