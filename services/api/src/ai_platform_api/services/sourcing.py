from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models.tables import Candidate, JobRequirement
from .embeddings import embed_text


async def retrieve_candidates(session: Session, job: JobRequirement, limit: int = 10) -> list[Candidate]:
    query_text = job.context or job.title
    (vector,) = await embed_text([query_text])
    job.embedding = vector
    session.add(job)
    session.flush()

    stmt = select(Candidate).order_by(Candidate.embedding.cosine_distance(vector)).limit(limit)
    return session.scalars(stmt).all()
