from app.tools.schemas import (
    ClaimLineItem,
    CalculationResult,
    ClaimCalculationSummary,
)

from app.tools.depreciation import (
    get_part_depreciation_rate,
)

from app.tools.deductible import (
    calculate_compulsory_deductible,
)


def calculate_claim(
    line_items: list[ClaimLineItem],
    vehicle_age_years: float,
    engine_cc: int,
    vehicle_type: str = "private car",
    zero_depreciation_active: bool = False,
) -> ClaimCalculationSummary:
    """
    Calculate claim payable amount deterministically.

    The LLM should never perform these calculations.
    """

    if not line_items:
        raise ValueError(
            "At least one claim line item is required."
        )

    calculation_results = []

    total_claimed = 0.0
    total_depreciation = 0.0
    total_after_depreciation = 0.0

    for item in line_items:

        depreciation_rate = (
            get_part_depreciation_rate(
                category=item.category,
                vehicle_age_years=vehicle_age_years,
            )
        )

        # Zero depreciation add-on removes the standard
        # depreciation for eligible parts in our synthetic
        # development model.
        if zero_depreciation_active:
            depreciation_rate = 0.0

        depreciation_amount = (
            item.claimed_amount
            * depreciation_rate
        )

        amount_after_depreciation = (
            item.claimed_amount
            - depreciation_amount
        )

        total_claimed += item.claimed_amount
        total_depreciation += depreciation_amount
        total_after_depreciation += (
            amount_after_depreciation
        )

        calculation_results.append(
            CalculationResult(
                part_name=item.part_name,
                category=item.category,
                claimed_amount=item.claimed_amount,
                depreciation_rate=depreciation_rate,
                depreciation_amount=depreciation_amount,
                amount_after_depreciation=(
                    amount_after_depreciation
                ),
                add_on_applied=(
                    zero_depreciation_active
                ),
                payable_before_deductible=(
                    amount_after_depreciation
                ),
            )
        )

    deductible = calculate_compulsory_deductible(
        engine_cc=engine_cc,
        vehicle_type=vehicle_type,
    )

    final_payable = max(
        total_after_depreciation - deductible,
        0.0,
    )

    return ClaimCalculationSummary(
        total_claimed=total_claimed,
        total_depreciation=total_depreciation,
        total_after_depreciation=(
            total_after_depreciation
        ),
        deductible=deductible,
        final_payable=final_payable,
        line_items=calculation_results,
    )