"\"\"\"Candidate sourcing agent mock.\"\"\""

from __future__ import annotations

from typing import Dict, List

from ..models import Candidate, JobRequirement

# In-memory candidate pool emulating a vector/graph query.
SEED_CANDIDATES: Dict[str, Candidate] = {
    "cand-001": Candidate(
        id="cand-001",
        full_name="Asha Rao",
        location="SF",
        skills=["Python", "LLMs", "FastAPI"],
        years_experience=6,
        summary="Built conversational AI for HR tech scale-up.",
    ),
    "cand-002": Candidate(
        id="cand-002",
        full_name="Mateo Silva",
        location="Remote",
        skills=["React", "TypeScript", "Node.js"],
        years_experience=5,
        summary="Full-stack dev with ATS integration experience.",
    ),
    "cand-003": Candidate(
        id="cand-003",
        full_name="Sara Ibrahim",
        location="NYC",
        skills=["Python", "AWS", "Data Engineering"],
        years_experience=8,
        summary="Led data platform for recruitment analytics.",
    ),
}


def retrieve(job: JobRequirement, limit: int = 5) -> List[Candidate]:
    """Simple keyword matcher to mimic hybrid retrieval."""
    preferred_skills = set(s.lower() for s in job.must_have_skills)
    ranked: List[tuple[Candidate, int]] = []
    for cand in SEED_CANDIDATES.values():
        score = sum(1 for s in cand.skills if s.lower() in preferred_skills)
        ranked.append((cand, score))
    ranked.sort(key=lambda x: x[1], reverse=True)
    return [cand for cand, _ in ranked[:limit]]
