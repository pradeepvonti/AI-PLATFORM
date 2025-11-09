"\"\"\"Simple orchestration glue for the prototype.\"\"\""

from __future__ import annotations

from .agents import intake, ranking, sourcing
from .models import JobRequirement, Recommendation


def run_intake(prompt: str) -> JobRequirement:
    return intake.intake_agent.capture(prompt)


def generate_recommendations(job_id: str) -> list[Recommendation]:
    job = intake.intake_agent.get(job_id)
    if not job:
        raise ValueError(f"Unknown job id {job_id}")
    candidates = sourcing.retrieve(job)
    return ranking.rank(job, candidates)
