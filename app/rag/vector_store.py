from pathlib import Path

from langchain_community.vectorstores import FAISS

from app.rag.embeddings import create_embeddings


def build_vector_store(
    chunks: list[dict],
    persist_directory: str = "data/vector_store",
):
    """
    Build a FAISS vector store from knowledge-base chunks.
    """

    if not chunks:
        raise ValueError(
            "No document chunks were provided."
        )

    embeddings = create_embeddings()

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    metadatas = [
        {
            "source": chunk["source"],
            "file_name": chunk["file_name"],
            "document_type": chunk["document_type"],
            "chunk_id": chunk["chunk_id"],
        }
        for chunk in chunks
    ]

    vector_store = FAISS.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
    )

    persist_path = Path(persist_directory)

    persist_path.mkdir(
        parents=True,
        exist_ok=True,
    )

    vector_store.save_local(
        str(persist_path)
    )

    return vector_store


def load_vector_store(
    persist_directory: str = "data/vector_store",
):
    """
    Load an existing FAISS vector store.
    """

    embeddings = create_embeddings()

    return FAISS.load_local(
        persist_directory,
        embeddings,
        allow_dangerous_deserialization=True,
    )