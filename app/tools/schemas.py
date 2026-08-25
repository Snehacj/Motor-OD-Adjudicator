from pydantic import BaseModel, Field


class ClaimLineItem(BaseModel):
    part_name: str
    category: str
    claimed_amount: float = Field(ge=0)


class Evidence(BaseModel):
    source: str
    document_type: str
    text: str
    score: float | None = None


class CalculationResult(BaseModel):
    part_name: str
    category: str
    claimed_amount: float

    depreciation_rate: float
    depreciation_amount: float
    amount_after_depreciation: float

    add_on_applied: bool
    payable_before_deductible: float

    evidence: list[Evidence] = []


class ClaimCalculationSummary(BaseModel):
    total_claimed: float
    total_depreciation: float
    total_after_depreciation: float

    deductible: float
    final_payable: float

    deductible_evidence: list[Evidence] = []

    line_items: list[CalculationResult]