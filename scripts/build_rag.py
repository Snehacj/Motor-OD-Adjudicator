from app.rag.document_loader import load_documents
from app.rag.chunker import chunk_documents
from app.rag.vector_store import build_vector_store


KNOWLEDGE_BASE = "data/knowledge_base"


def main():

    print("=" * 60)
    print("BUILDING IMT / POLICY RAG")
    print("=" * 60)

    print("\nLoading documents...")

    documents = load_documents(
        KNOWLEDGE_BASE
    )

    print(
        f"Loaded documents: {len(documents)}"
    )

    print("\nCreating chunks...")

    chunks = chunk_documents(
        documents
    )

    print(
        f"Created chunks: {len(chunks)}"
    )

    print("\nBuilding FAISS vector store...")

    build_vector_store(
        chunks
    )

    print("\nRAG vector store created successfully!")


if __name__ == "__main__":
    main()