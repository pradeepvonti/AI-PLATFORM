from __future__ import annotations

from datetime import datetime
from typing import List

from pydantic import BaseModel

from .candidate import CandidateRead


class RecommendationRead(BaseModel):
    candidate: CandidateRead
    job_id: str
    fit_score: float
    reason_codes: List[str]
    explanation: str | None = None
    created_at: datetime
