from datetime import datetime, timezone
from pydantic import BaseModel, Field


class AuditRecord(BaseModel):
    claim_id: str
    timestamp: str

    source_document: str

    extracted_claim: dict

    pii_detection_count: int = 0

    calculation: dict

    adjudication: str

    decision: str = "UNKNOWN"

    missing_information: list[str] = Field(
        default_factory=list
    )


def create_audit_record(
    claim_id: str,
    source_document: str,
    extracted_claim: dict,
    pii_detection_count: int,
    calculation: dict,
    adjudication: str,
) -> AuditRecord:

    decision = "UNKNOWN"

    adjudication_upper = (
        adjudication.upper()
    )

    if "REFER_TO_HUMAN" in adjudication_upper:
        decision = "REFER_TO_HUMAN"

    elif "APPROVE" in adjudication_upper:
        decision = "APPROVE"

    elif "REJECT" in adjudication_upper:
        decision = "REJECT"

    return AuditRecord(
        claim_id=claim_id,
        timestamp=datetime.now(
            timezone.utc
        ).isoformat(),

        source_document=source_document,

        extracted_claim=extracted_claim,

        pii_detection_count=(
            pii_detection_count
        ),

        calculation=calculation,

        adjudication=adjudication,

        decision=decision,
    )