from pathlib import Path

from app.ingestion.pdf_parser import extract_text_from_pdf
from app.ingestion.text_normalizer import normalize_text


def process_document(file_path: str) -> dict:
    """
    Process a supported document and return structured data.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Currently only PDF files are supported.")

    raw_text = extract_text_from_pdf(file_path)

    normalized_text = normalize_text(raw_text)

    return {
        "file_name": path.name,
        "file_type": "pdf",
        "file_path": str(path),
        "raw_text": raw_text,
        "normalized_text": normalized_text,
        "character_count": len(normalized_text),
    }