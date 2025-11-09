"\"\"\"FastAPI entrypoint showcasing intake + recommendation flow.\"\"\""

from __future__ import annotations

from fastapi import FastAPI, HTTPException

from ..models import JobRequirement, Recommendation
from .. import workflows

app = FastAPI(title="AI Recruitment Prototype")


@app.post("/jobs/intake", response_model=JobRequirement)
def create_job(prompt: str) -> JobRequirement:
    """
    Accepts free-text recruiter prompt and returns structured job requirement.
    In production we would enforce auth + track recruiter context here.
    """
    return workflows.run_intake(prompt)


@app.get("/jobs/{job_id}/recommendations", response_model=list[Recommendation])
def get_recommendations(job_id: str) -> list[Recommendation]:
    try:
        return workflows.generate_recommendations(job_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
