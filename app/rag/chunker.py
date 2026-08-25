from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_documents(
    documents: list[dict],
    chunk_size: int = 500,
    chunk_overlap: int = 50,
) -> list[dict]:
    """
    Split knowledge-base documents into retrieval chunks.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    chunks = []

    for document in documents:

        split_texts = splitter.split_text(
            document["text"]
        )

        for index, text in enumerate(split_texts):

            chunks.append(
                {
                    "text": text,
                    "source": document["source"],
                    "file_name": document["file_name"],
                    "document_type": document[
                        "document_type"
                    ],
                    "chunk_id": index,
                }
            )

    return chunks