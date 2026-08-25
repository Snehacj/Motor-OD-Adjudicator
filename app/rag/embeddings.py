from langchain_huggingface import HuggingFaceEmbeddings


def create_embeddings():
    """
    Create a local embedding model.

    The model runs locally and does not require
    an additional API key.
    """

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )