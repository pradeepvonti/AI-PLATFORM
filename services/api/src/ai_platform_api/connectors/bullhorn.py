from __future__ import annotations

from typing import Any, Iterable

import httpx

from .base import ATSConnector


class BullhornConnector(ATSConnector):
    base_url = "https://rest.bullhornstaffing.com/rest-services"

    async def _client(self) -> httpx.AsyncClient:
        if not self.api_key:
            raise ValueError("Bullhorn connector requires session token")
        headers = {"BhRestToken": self.api_key}
        return httpx.AsyncClient(headers=headers)

    async def list_jobs(self) -> Iterable[dict[str, Any]]:
        async with await self._client() as client:
            response = await client.get(f"{self.base_url}/entity/JobOrder")
            response.raise_for_status()
            return response.json().get("data", [])

    async def list_candidates(self, job_external_id: str) -> Iterable[dict[str, Any]]:
        async with await self._client() as client:
            response = await client.get(
                f"{self.base_url}/search/Candidate",
                params={"query": f"jobSubmission.jobOrder.id:{job_external_id}"},
            )
            response.raise_for_status()
            return response.json().get("data", [])

    async def push_recommendation(self, payload: dict[str, Any]) -> None:
        async with await self._client() as client:
            response = await client.put(
                f"{self.base_url}/entity/Submission/{payload['submission_id']}",
                json={"customText10": payload["note"]},
            )
            response.raise_for_status()
