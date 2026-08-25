from app.rag.retriever import PolicyRetriever


class PolicyVerifier:

    def __init__(self):
        self.retriever = PolicyRetriever()

    def verify_imt(
        self,
        vehicle_age: str,
        part_category: str,
    ) -> list[dict]:

        query = (
            f"vehicle age {vehicle_age} "
            f"part category {part_category} "
            f"depreciation"
        )

        return self.retriever.search(
            query=query,
            k=3,
            document_type="imt",
        )

    def verify_addon(
        self,
        addon_name: str,
    ) -> list[dict]:

        query = (
            f"{addon_name} "
            f"coverage endorsement wording"
        )

        return self.retriever.search(
            query=query,
            k=3,
            document_type="addon",
        )

    def verify_deductible(
        self,
        engine_cc: int,
        vehicle_type: str = "private car",
    ) -> list[dict]:

        query = (
            f"{vehicle_type} "
            f"engine capacity {engine_cc}cc "
            f"compulsory deductible"
        )

        return self.retriever.search(
            query=query,
            k=3,
            document_type="deductible",
        )

    def verify_policy(
        self,
        query: str,
    ) -> list[dict]:

        return self.retriever.search(
            query=query,
            k=3,
            document_type="policy",
        )