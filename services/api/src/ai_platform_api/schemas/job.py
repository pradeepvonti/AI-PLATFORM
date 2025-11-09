from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class JobRequirementCreate(BaseModel):
    title: str
    level: Optional[str] = None
    location: Optional[str] = None
    must_have_skills: List[str] = Field(default_factory=list)
    nice_to_have_skills: List[str] = Field(default_factory=list)
    salary_band: dict | None = None
    context: Optional[str] = None


class JobRequirementRead(JobRequirementCreate):
    id: str
    status: str
    created_at: datetime
