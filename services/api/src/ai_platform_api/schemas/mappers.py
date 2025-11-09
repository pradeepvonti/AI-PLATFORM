from __future__ import annotations

from ..models.tables import Candidate, JobRequirement, Recommendation
from .candidate import CandidateRead
from .job import JobRequirementRead
from .recommendation import RecommendationRead


def job_to_schema(job: JobRequirement) -> JobRequirementRead:
    return JobRequirementRead(
        id=job.id,
        title=job.title,
        level=job.level,
        location=job.location,
        must_have_skills=job.must_have_skills or [],
        nice_to_have_skills=job.nice_to_have_skills or [],
        salary_band=job.salary_band or {},
        context=job.context,
        status=job.status,
        created_at=job.created_at,
    )


def candidate_to_schema(candidate: Candidate) -> CandidateRead:
    return CandidateRead(
        id=candidate.id,
        full_name=candidate.full_name,
        email=candidate.email,
        location=candidate.location,
        headline=candidate.headline,
        years_experience=candidate.years_experience,
        primary_skills=candidate.primary_skills or [],
        availability=candidate.availability,
        summary=candidate.summary,
        created_at=candidate.created_at,
    )


def recommendation_to_schema(
    recommendation: Recommendation, candidate: Candidate
) -> RecommendationRead:
    return RecommendationRead(
        candidate=candidate_to_schema(candidate),
        job_id=recommendation.job_id,
        fit_score=recommendation.fit_score,
        reason_codes=recommendation.reason_codes or [],
        explanation=recommendation.explanation,
        created_at=recommendation.created_at,
    )
