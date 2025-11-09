"\"\"\"Lightweight requirement intake agent stub.\"\"\""

from __future__ import annotations

import uuid
from typing import Dict

from ..models import JobRequirement


class IntakeAgent:
    """Simulates turning free-form recruiter input into a structured job card."""

    def __init__(self) -> None:
        self._jobs: Dict[str, JobRequirement] = {}

    def capture(self, prompt: str) -> JobRequirement:
        """
        Extremely simplified heuristic parser.
        In production this would call an LLM with extraction prompts + validation.
        """
        tokens = prompt.split()
        title = " ".join(tokens[:3]) if tokens else "Unknown Role"
        must_have = [t.strip(",.") for t in tokens if t.endswith(("JS", "Python", "Java"))]
        job = JobRequirement(
            id=str(uuid.uuid4()),
            title=title,
            must_have_skills=must_have,
            context=prompt,
        )
        self._jobs[job.id] = job
        return job

    def get(self, job_id: str) -> JobRequirement | None:
        return self._jobs.get(job_id)


intake_agent = IntakeAgent()
