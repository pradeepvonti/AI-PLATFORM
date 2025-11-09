from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class CandidateBase(BaseModel):
    full_name: str
    email: Optional[str] = None
    location: Optional[str] = None
    headline: Optional[str] = None
    years_experience: Optional[float] = None
    primary_skills: List[str] = Field(default_factory=list)
    availability: Optional[str] = None
    summary: Optional[str] = None


class CandidateRead(CandidateBase):
    id: str
    created_at: datetime
