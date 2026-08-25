from app.rag.policy_verifier import PolicyVerifier

from app.tools.rule_parser import (
    parse_depreciation_rate,
    parse_deductible,
)

from app.tools.schemas import (
    ClaimLineItem,
    CalculationResult,
    ClaimCalculationSummary,
    Evidence,
)


class RAGGroundedCalculator:

    def __init__(self):
        self.verifier = PolicyVerifier()

    def _convert_evidence(
        self,
        results: list[dict],
    ) -> list[Evidence]:

        return [
            Evidence(
                source=result["file_name"],
                document_type=result[
                    "document_type"
                ],
                text=result["text"],
                score=result.get("score"),
            )
            for result in results
        ]

    def calculate(
        self,
        line_items: list[ClaimLineItem],
        vehicle_age_years: float,
        engine_cc: int,
        vehicle_type: str = "private car",
        zero_depreciation_active: bool = False,
    ) -> ClaimCalculationSummary:

        if not line_items:
            raise ValueError(
                "At least one claim line item is required."
            )

        # --------------------------------------------------
        # Retrieve deductible evidence
        # --------------------------------------------------

        deductible_results = (
            self.verifier.verify_deductible(
                engine_cc=engine_cc,
                vehicle_type=vehicle_type,
            )
        )

        if not deductible_results:
            raise ValueError(
                "No deductible evidence retrieved."
            )

        deductible_text = "\n".join(
            result["text"]
            for result in deductible_results
        )

        deductible = parse_deductible(
            deductible_text,
            engine_cc,
        )

        deductible_evidence = (
            self._convert_evidence(
                deductible_results
            )
        )

        # --------------------------------------------------
        # Calculate line items
        # --------------------------------------------------

        calculation_results = []

        total_claimed = 0.0
        total_depreciation = 0.0
        total_after_depreciation = 0.0

        for item in line_items:

            imt_results = (
                self.verifier.verify_imt(
                    vehicle_age=str(
                        vehicle_age_years
                    ),
                    part_category=item.category,
                )
            )

            if not imt_results:
                raise ValueError(
                    f"No IMT evidence found for "
                    f"{item.part_name}"
                )

            imt_text = "\n".join(
                result["text"]
                for result in imt_results
            )

            depreciation_rate = (
                parse_depreciation_rate(
                    retrieved_text=imt_text,
                    vehicle_age_years=vehicle_age_years,
                    category=item.category,
                )
            )

            # --------------------------------------------------
            # Zero depreciation
            # --------------------------------------------------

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

            total_claimed += (
                item.claimed_amount
            )

            total_depreciation += (
                depreciation_amount
            )

            total_after_depreciation += (
                amount_after_depreciation
            )

            calculation_results.append(
                CalculationResult(
                    part_name=item.part_name,
                    category=item.category,
                    claimed_amount=item.claimed_amount,
                    depreciation_rate=(
                        depreciation_rate
                    ),
                    depreciation_amount=(
                        depreciation_amount
                    ),
                    amount_after_depreciation=(
                        amount_after_depreciation
                    ),
                    add_on_applied=(
                        zero_depreciation_active
                    ),
                    payable_before_deductible=(
                        amount_after_depreciation
                    ),
                    evidence=self._convert_evidence(
                        imt_results
                    ),
                )
            )

        # --------------------------------------------------
        # Final payable
        # --------------------------------------------------

        final_payable = max(
            total_after_depreciation
            - deductible,
            0.0,
        )

        return ClaimCalculationSummary(
            total_claimed=total_claimed,
            total_depreciation=(
                total_depreciation
            ),
            total_after_depreciation=(
                total_after_depreciation
            ),
            deductible=deductible,
            final_payable=final_payable,
            deductible_evidence=(
                deductible_evidence
            ),
            line_items=calculation_results,
        )