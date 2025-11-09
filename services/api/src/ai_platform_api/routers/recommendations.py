from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import session_scope
from ..models.tables import JobRequirement
from ..schemas.mappers import recommendation_to_schema
from ..schemas.recommendation import RecommendationRead
from ..services import ranking, sourcing

router = APIRouter(prefix="/v1/recommendations", tags=["recommendations"])


def get_session():
    with session_scope() as session:
        yield session


@router.post("/{job_id}", response_model=list[RecommendationRead])
async def generate(job_id: str, session: Session = Depends(get_session)):
    job = session.get(JobRequirement, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    candidates = await sourcing.retrieve_candidates(session, job)
    recs = ranking.rank_candidates(job, candidates)
    candidate_index = {candidate.id: candidate for candidate in candidates}
    for rec in recs:
        session.add(rec)
    session.flush()

    return [
        recommendation_to_schema(rec, candidate_index[rec.candidate_id]) for rec in recs if rec.candidate_id in candidate_index
    ]
