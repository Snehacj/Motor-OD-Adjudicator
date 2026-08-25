from app.ingestion.document_processor import (
    process_document,
)

from app.privacy.anonymizer import (
    PIIMasker,
)

from app.claim.extractor import (
    extract_claim_data,
)

from app.claim.schemas import (
    ClaimData,
)


class PDFClaimProcessor:

    def __init__(self):
        self.pii_masker = PIIMasker()

    def process(
        self,
        file_path: str,
        claim_id: str,
    ) -> dict:

        # --------------------------------------------------
        # 1. Extract PDF text
        # --------------------------------------------------

        document = process_document(
            file_path
        )

        raw_text = document[
            "raw_text"
        ]

        normalized_text = document[
            "normalized_text"
        ]

        # --------------------------------------------------
        # 2. Mask PII
        # --------------------------------------------------

        privacy_result = self.pii_masker.mask(
            normalized_text
        )

        masked_text = privacy_result[
            "masked_text"
        ]

        # --------------------------------------------------
        # 3. Extract structured claim data
        # --------------------------------------------------

        claim = extract_claim_data(
            text=masked_text,
            claim_id=claim_id,
        )

        return {
            "document": document,
            "privacy": privacy_result,
            "claim": claim,
        }