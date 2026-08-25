from app.memory.mem0_client import create_mem0_client


class ClaimMemory:

    def __init__(self):
        self.client = create_mem0_client()

    def add_claim_facts(
        self,
        claim_id: str,
        facts: list[str],
    ):
        """
        Store safe claim facts in Mem0.
        """

        if not facts:
            raise ValueError(
                "No claim facts provided."
            )

        messages = [
            {
                "role": "user",
                "content": fact,
            }
            for fact in facts
        ]

        result = self.client.add(
            messages,
            user_id=claim_id,
        )

        return result

    def search_claim(
        self,
        claim_id: str,
        query: str,
        limit: int = 5,
    ):
        """
        Search memories associated with a specific claim.
        """

        if not query.strip():
            raise ValueError(
                "Memory search query cannot be empty."
            )

        return self.client.search(
            query,
            filters={
                "user_id": claim_id
            },
            limit=limit,
        )