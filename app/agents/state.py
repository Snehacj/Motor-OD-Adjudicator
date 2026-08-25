from typing import Any, TypedDict


class AdjudicationState(TypedDict, total=False):
    claim_id: str

    vehicle_age_years: float
    engine_cc: int
    vehicle_type: str

    policy_type: str
    ncb_percentage: int
    zero_depreciation_active: bool

    claim_line_items: list[dict[str, Any]]

    claim_memory: list[dict[str, Any]]

    calculation_result: dict[str, Any]

    decision: str
    reasoning: str

    missing_information: list[str]

    evidence: list[dict[str, Any]]