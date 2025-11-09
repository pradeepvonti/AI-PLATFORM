from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..agents import intake as intake_agent
from ..database import session_scope
from ..models.tables import JobRequirement
from ..schemas.intake import IntakeRequest
from ..schemas.job import JobRequirementRead
from ..schemas.mappers import job_to_schema

router = APIRouter(prefix="/v1/jobs", tags=["jobs"])


def get_session():
    with session_scope() as session:
        yield session


@router.post("/intake", response_model=JobRequirementRead)
async def capture_job(req: IntakeRequest, session: Session = Depends(get_session)):
    payload = await intake_agent.capture_job(req.brief)
    job = JobRequirement(
        id=intake_agent.generate_job_id(),
        title=payload.title,
        level=payload.level,
        location=payload.location,
        must_have_skills=payload.must_have_skills,
        nice_to_have_skills=payload.nice_to_have_skills,
        salary_band=payload.salary_band or {},
        context=payload.context,
    )
    session.add(job)
    session.flush()
    return job_to_schema(job)


@router.get("/{job_id}", response_model=JobRequirementRead)
def get_job(job_id: str, session: Session = Depends(get_session)):
    job = session.get(JobRequirement, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job_to_schema(job)
