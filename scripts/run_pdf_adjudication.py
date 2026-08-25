import sys

from app.claim.pdf_claim_processor import (
    PDFClaimProcessor,
)

from app.pipeline.claim_pipeline import (
    ClaimPipeline,
)

from app.pipeline.result_formatter import (
    print_pipeline_result,
)

from app.tools.schemas import (
    ClaimLineItem,
)
from app.audit.audit_schema import (
    create_audit_record,
)

from app.audit.audit_logger import (
    AuditLogger,
)

def main():

    print("=" * 70)
    print("MOTOR OD PDF ADJUDICATION SYSTEM")
    print("=" * 70)

    # --------------------------------------------------
    # 1. Validate command-line argument
    # --------------------------------------------------

    if len(sys.argv) < 2:

        print("\nUsage:")
        print(
            'python -m scripts.run_pdf_adjudication '
            '"path\\to\\claim.pdf"'
        )

        return

    pdf_path = sys.argv[1]

    print("\n[1/5] Processing claim PDF...")

    # --------------------------------------------------
    # 2. PDF → PII masking → ClaimData
    # --------------------------------------------------

    processor = PDFClaimProcessor()

    claim_result = processor.process(
        file_path=pdf_path,
        claim_id="CLM-PDF-E2E-001",
    )

    claim = claim_result["claim"]

    print(
        f"Claim extracted: {claim.claim_id}"
    )

    print(
        f"Vehicle: "
        f"{claim.vehicle.age_years:.2f} years, "
        f"{claim.vehicle.engine_cc}cc"
    )

    print(
        f"Line items: "
        f"{len(claim.line_items)}"
    )

    # --------------------------------------------------
    # 3. Convert ClaimData items to pipeline items
    # --------------------------------------------------

    line_items = [
        ClaimLineItem(
            part_name=item.part_name,
            category=item.category,
            claimed_amount=item.claimed_amount,
        )
        for item in claim.line_items
    ]

    print("\n[2/5] Initializing adjudication pipeline...")

    pipeline = ClaimPipeline()

    # --------------------------------------------------
    # 4. Run adjudication
    # --------------------------------------------------

    print(
        "\n[3/5] Running adjudication..."
    )

    result = pipeline.run(
        claim_id=claim.claim_id,

        vehicle_age_years=(
            claim.vehicle.age_years
        ),

        engine_cc=(
            claim.vehicle.engine_cc
        ),

        vehicle_type=(
            claim.vehicle.vehicle_type
        ),

        policy_type=(
            claim.policy.policy_type
        ),

        ncb_percentage=(
            claim.policy.ncb_percentage
        ),

        zero_depreciation_active=(
            claim.policy.zero_depreciation_active
        ),

        line_items=line_items,
        
        accident_description=(
            claim.accident_description
        ),

        compulsory_excess=(
            claim.policy.compulsory_excess
        ),
    
    )

    print(
        "[4/5] Claim adjudication completed."
    )
        # --------------------------------------------------
    # 5. Create audit record
    # --------------------------------------------------

    adjudication_text = result[
        "adjudication"
    ]

    audit_record = create_audit_record(
        claim_id=claim.claim_id,

        source_document=(
            claim_result["document"]["file_name"]
        ),

        extracted_claim=(
            claim.model_dump()
        ),

        pii_detection_count=len(
            claim_result[
                "privacy"
            ]["detections"]
        ),

        calculation=(
            result["calculation"]
        ),

        adjudication=(
            adjudication_text
        ),
    )

    audit_logger = AuditLogger()

    audit_file = audit_logger.save(
        audit_record
    )

    print(
        f"\nAudit record saved: {audit_file}"
    )

    # --------------------------------------------------
    # 5. Display result
    # --------------------------------------------------

    print(
        "\n[6/6] Final result:"
    )

    print_pipeline_result(result)


if __name__ == "__main__":
    main()