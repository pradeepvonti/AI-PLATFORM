"\"\"\"Shared data models for the prototype services.\"\"\""

from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class JobRequirement(BaseModel):
    id: str
    title: str
    level: Optional[str] = None
    location: Optional[str] = None
    must_have_skills: List[str] = Field(default_factory=list)
    nice_to_have_skills: List[str] = Field(default_factory=list)
    salary_range: Optional[str] = None
    context: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Candidate(BaseModel):
    id: str
    full_name: str
    location: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    years_experience: Optional[float] = None
    availability: Optional[str] = None
    summary: Optional[str] = None


class ScreeningSummary(BaseModel):
    candidate_id: str
    job_id: str
    highlights: str
    confidence: float


class Recommendation(BaseModel):
    candidate: Candidate
    job_id: str
    fit_score: float
    reason_codes: List[str] = Field(default_factory=list)

