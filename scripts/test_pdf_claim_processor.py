import sys

from app.claim.pdf_claim_processor import (
    PDFClaimProcessor,
)


def main():

    print("=" * 60)
    print("PDF CLAIM PROCESSOR TEST")
    print("=" * 60)

    if len(sys.argv) < 2:
        print(
            "\nUsage:"
        )

        print(
            "python -m scripts.test_pdf_claim_processor "
            "<pdf_path>"
        )

        return

    pdf_path = sys.argv[1]

    claim_id = "CLM-PDF-001"

    processor = PDFClaimProcessor()

    print("\n[1] Processing PDF...")

    result = processor.process(
        file_path=pdf_path,
        claim_id=claim_id,
    )

    print("PDF processing completed.")

    # --------------------------------------------------
    # Document
    # --------------------------------------------------

    document = result["document"]

    print("\n" + "=" * 60)
    print("DOCUMENT")
    print("=" * 60)

    print(
        f"File: {document['file_name']}"
    )

    print(
        f"Characters: "
        f"{document['character_count']}"
    )

    # --------------------------------------------------
    # Privacy
    # --------------------------------------------------

    privacy = result["privacy"]

    print("\n" + "=" * 60)
    print("PII REDACTION")
    print("=" * 60)

    print(
        f"Detections: "
        f"{len(privacy['detections'])}"
    )

    print(
        "\nMasked text:\n"
    )

    print(
        privacy["masked_text"]
    )

    # --------------------------------------------------
    # Claim
    # --------------------------------------------------

    claim = result["claim"]

    print("\n" + "=" * 60)
    print("STRUCTURED CLAIM")
    print("=" * 60)

    print(
        claim.model_dump_json(
            indent=2
        )
    )


if __name__ == "__main__":
    main()