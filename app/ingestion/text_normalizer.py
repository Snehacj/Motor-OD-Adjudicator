import re


def normalize_text(text: str) -> str:
    """
    Normalize extracted document text.

    Removes unnecessary whitespace while preserving
    meaningful line breaks.
    """

    if not text:
        return ""

    # Normalize different newline formats
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove trailing spaces
    lines = [line.strip() for line in text.split("\n")]

    # Remove empty lines
    lines = [line for line in lines if line]

    # Combine multiple spaces into one
    normalized_lines = []

    for line in lines:
        line = re.sub(r"[ \t]+", " ", line)
        normalized_lines.append(line)

    return "\n".join(normalized_lines)