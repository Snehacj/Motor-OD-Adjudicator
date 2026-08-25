from app.pipeline.claim_pipeline import (
    ClaimPipeline,
)

from app.pipeline.result_formatter import (
    print_pipeline_result,
)

from app.tools.schemas import (
    ClaimLineItem,
)


def main():

    print("=" * 70)
    print("MOTOR OD ADJUDICATION SYSTEM")
    print("=" * 70)

    print("\n[1/4] Preparing claim...")

    claim_id = "CLM-E2E-001"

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

    print("[2/4] Initializing adjudication pipeline...")

    pipeline = ClaimPipeline()

    print("[3/4] Running claim adjudication...")

    result = pipeline.run(
        claim_id=claim_id,
        vehicle_age_years=vehicle_age_years,
        engine_cc=engine_cc,
        vehicle_type=vehicle_type,
        policy_type=policy_type,
        ncb_percentage=ncb_percentage,
        zero_depreciation_active=(
            zero_depreciation_active
        ),
        line_items=line_items,
    )

    print("[4/4] Claim processing completed.")

    print_pipeline_result(result)


if __name__ == "__main__":
    main()