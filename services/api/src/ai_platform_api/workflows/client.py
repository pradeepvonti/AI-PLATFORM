from __future__ import annotations

from temporalio.client import Client

from ..config import get_settings

settings = get_settings()


async def get_temporal_client() -> Client:
    return await Client.connect(settings.temporal_target_host)
