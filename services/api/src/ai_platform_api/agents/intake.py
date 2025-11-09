from __future__ import annotations

import uuid
from typing import Any

from langchain.prompts import PromptTemplate
from langchain.schema import BaseOutputParser
from langchain_openai import ChatOpenAI

from ..config import get_settings
from ..schemas.job import JobRequirementCreate

settings = get_settings()
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2)

PROMPT = PromptTemplate.from_template(
    """
    You are an intake specialist for a recruiting agency.
    Extract structured fields from the recruiter brief below.

    Provide JSON with keys:
    title, level, location, must_have_skills (list), nice_to_have_skills (list),
    salary_band (object with currency/min/max), context.

    Recruiter brief:
    {brief}
    """
)


class JobParser(BaseOutputParser[dict[str, Any]]):
    def parse(self, text: str) -> dict[str, Any]:
        import json

        return json.loads(text)


async def capture_job(brief: str) -> JobRequirementCreate:
    chain = PROMPT | llm | JobParser()
    payload = await chain.ainvoke({"brief": brief})
    return JobRequirementCreate(**payload)


def generate_job_id() -> str:
    return str(uuid.uuid4())
