from __future__ import annotations

from typing import Any, Iterable, List

import httpx

from .base import ATSConnector


class GreenhouseConnector(ATSConnector):
    base_url = "https://harvest.greenhouse.io/v1"

    async def list_jobs(self) -> Iterable[dict[str, Any]]:
        async with httpx.AsyncClient(auth=(self.api_key or "", "")) as client:
            response = await client.get(f"{self.base_url}/jobs")
            response.raise_for_status()
            return response.json()

    async def list_candidates(self, job_external_id: str) -> Iterable[dict[str, Any]]:
        async with httpx.AsyncClient(auth=(self.api_key or "", "")) as client:
            response = await client.get(
                f"{self.base_url}/candidates", params={"job_id": job_external_id}
            )
            response.raise_for_status()
            return response.json()

    async def push_recommendation(self, payload: dict[str, Any]) -> None:
        async with httpx.AsyncClient(auth=(self.api_key or "", "")) as client:
            response = await client.post(
                f"{self.base_url}/applications/{payload['application_id']}/activity",
                json={"note": payload["note"]},
            )
            response.raise_for_status()
