from mem0 import MemoryClient

from app.config import settings


def create_mem0_client() -> MemoryClient:
    """
    Create the Mem0 hosted API client.
    """

    if not settings.mem0_api_key:
        raise ValueError(
            "MEM0_API_KEY is not configured in .env"
        )

    return MemoryClient(
        api_key=settings.mem0_api_key
    )