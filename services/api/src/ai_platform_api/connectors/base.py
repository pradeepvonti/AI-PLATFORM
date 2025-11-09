from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Iterable


class ATSConnector(ABC):
    """Base interface for ATS connectors."""

    def __init__(self, api_key: str | None = None, **client_kwargs: Any) -> None:
        self.api_key = api_key
        self.client_kwargs = client_kwargs

    @abstractmethod
    async def list_jobs(self) -> Iterable[dict[str, Any]]:
        ...

    @abstractmethod
    async def list_candidates(self, job_external_id: str) -> Iterable[dict[str, Any]]:
        ...

    @abstractmethod
    async def push_recommendation(self, payload: dict[str, Any]) -> None:
        ...
