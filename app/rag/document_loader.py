from pathlib import Path


SUPPORTED_EXTENSIONS = {
    ".txt",
    ".md",
}


def get_document_type(file_path: Path) -> str:
    """
    Determine the knowledge-base document type from
    its parent directory.
    """

    parent = file_path.parent.name.lower()

    mapping = {
        "imt": "imt",
        "addon_wordings": "addon",
        "deductible_schedules": "deductible",
        "policy_wordings": "policy",
    }

    return mapping.get(parent, "general")


def load_documents(directory: str) -> list[dict]:
    """
    Load supported knowledge-base documents.
    """

    directory_path = Path(directory)

    if not directory_path.exists():
        raise FileNotFoundError(
            f"Knowledge-base directory not found: {directory}"
        )

    documents = []

    for file_path in directory_path.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        text = file_path.read_text(
            encoding="utf-8"
        )

        if not text.strip():
            continue

        documents.append(
            {
                "source": str(file_path),
                "file_name": file_path.name,
                "document_type": get_document_type(
                    file_path
                ),
                "text": text,
            }
        )

    return documents