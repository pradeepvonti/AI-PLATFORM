from __future__ import annotations

from typing import Sequence

from openai import AsyncOpenAI

from ..config import get_settings

settings = get_settings()
client = AsyncOpenAI(api_key=settings.openai_api_key)


async def embed_text(values: Sequence[str]) -> list[list[float]]:
    """
    Shared embedding helper. In production we might switch to text-embedding-3-large
    or an open-weight model hosted internally.
    """
    response = await client.embeddings.create(model="text-embedding-3-small", input=list(values))
    return [item.embedding for item in response.data]
