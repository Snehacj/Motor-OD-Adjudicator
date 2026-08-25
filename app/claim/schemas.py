from pydantic import BaseModel, Field


class VehicleInfo(BaseModel):
    age_years: float
    engine_cc: int
    vehicle_type: str = "private car"


class PolicyInfo(BaseModel):
    policy_type: str
    ncb_percentage: int = 0
    zero_depreciation_active: bool = False
    compulsory_excess: float = 0.0


class ClaimItem(BaseModel):
    part_name: str
    category: str
    claimed_amount: float = Field(ge=0)


class ClaimData(BaseModel):
    claim_id: str

    vehicle: VehicleInfo

    policy: PolicyInfo

    line_items: list[ClaimItem]

    # Accident information used by fraud detection.
    accident_description: str = ""

    # Keep the original extracted text for audit/debugging.
    raw_text: str = ""