from app.rag.vector_store import load_vector_store


class PolicyRetriever:

    def __init__(
        self,
        vector_store_path: str = "data/vector_store",
    ):
        self.vector_store = load_vector_store(
            vector_store_path
        )

    def search(
        self,
        query: str,
        k: int = 4,
        document_type: str | None = None,
    ) -> list[dict]:
        """
        Retrieve the most relevant policy/IMT chunks.

        document_type can be:
            imt
            addon
            deductible
            policy
            general
        """

        if document_type:
            filter_function = (
                lambda metadata:
                metadata.get("document_type")
                == document_type
            )

            results = (
                self.vector_store
                .similarity_search_with_score(
                    query,
                    k=k,
                    filter=filter_function,
                )
            )

        else:
            results = (
                self.vector_store
                .similarity_search_with_score(
                    query,
                    k=k,
                )
            )

        retrieved = []

        for document, score in results:

            retrieved.append(
                {
                    "text": document.page_content,
                    "source": document.metadata.get(
                        "source"
                    ),
                    "file_name": document.metadata.get(
                        "file_name"
                    ),
                    "document_type": document.metadata.get(
                        "document_type"
                    ),
                    "chunk_id": document.metadata.get(
                        "chunk_id"
                    ),
                    "score": float(score),
                }
            )

        return retrieved