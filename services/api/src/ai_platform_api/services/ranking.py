from __future__ import annotations

from typing import Iterable, List

from ..models.tables import Candidate, JobRequirement, Recommendation


def rank_candidates(job: JobRequirement, candidates: Iterable[Candidate]) -> List[Recommendation]:
    recs: List[Recommendation] = []
    for candidate in candidates:
        overlap = len(
            set(skill.lower() for skill in candidate.primary_skills or [])
            & set(skill.lower() for skill in job.must_have_skills or [])
        )
        exp = candidate.years_experience or 0
        fit_score = min(1.0, 0.35 + 0.1 * overlap + 0.05 * exp)
        reason_codes: list[str] = []
        if overlap:
            reason_codes.append("skill_overlap")
        if candidate.location and job.location and candidate.location == job.location:
            reason_codes.append("location_match")
        if exp >= 5:
            reason_codes.append("senior_experience")
        recs.append(
            Recommendation(
                job_id=job.id,
                candidate_id=candidate.id,
                fit_score=fit_score,
                reason_codes=reason_codes or ["baseline_fit"],
                explanation=f"{candidate.full_name} matches {overlap} required skills.",
            )
        )
    recs.sort(key=lambda r: r.fit_score, reverse=True)
    return recs
