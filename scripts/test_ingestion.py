from app.ingestion.document_processor import process_document


PDF_PATH = "data/synthetic_claims/normal/sample_garage_estimate.pdf"


def main():
    print("=" * 60)
    print("DOCUMENT INGESTION TEST")
    print("=" * 60)

    try:
        document = process_document(PDF_PATH)

        print("\nFile Name:")
        print(document["file_name"])

        print("\nFile Type:")
        print(document["file_type"])

        print("\nCharacter Count:")
        print(document["character_count"])

        print("\nExtracted Text:")
        print("-" * 60)
        print(document["normalized_text"])
        print("-" * 60)

        print("\nDocument ingestion successful!")

    except Exception as error:
        print("\nDocument ingestion failed.")
        print(f"Error: {error}")


if __name__ == "__main__":
    main()