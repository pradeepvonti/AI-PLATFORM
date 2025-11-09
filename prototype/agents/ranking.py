"\"\"\"Ranking agent that combines sourcing results with heuristic scoring.\"\"\""

from __future__ import annotations

from typing import List

from ..models import Candidate, JobRequirement, Recommendation


def score_candidate(candidate: Candidate, job: JobRequirement) -> float:
    hard_skills = set(s.lower() for s in job.must_have_skills)
    overlap = sum(1 for skill in candidate.skills if skill.lower() in hard_skills)
    exp_bonus = (candidate.years_experience or 0) / 10.0
    return min(1.0, 0.4 + 0.1 * overlap + 0.1 * exp_bonus)


def rank(job: JobRequirement, candidates: List[Candidate]) -> List[Recommendation]:
    recommendations = [
        Recommendation(
            candidate=c,
            job_id=job.id,
            fit_score=score_candidate(c, job),
            reason_codes=[
                "skill_overlap" if score_candidate(c, job) >= 0.6 else "baseline_fit"
            ],
        )
        for c in candidates
    ]
    recommendations.sort(key=lambda rec: rec.fit_score, reverse=True)
    return recommendations
