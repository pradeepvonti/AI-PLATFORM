from __future__ import annotations

from datetime import datetime
from typing import Any

from pgvector.sqlalchemy import Vector
from sqlalchemy import JSON, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class JobRequirement(Base):
    __tablename__ = "job_requirements"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    level: Mapped[str | None]
    location: Mapped[str | None]
    status: Mapped[str] = mapped_column(default="open")
    must_have_skills: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    nice_to_have_skills: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    salary_band: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
    context: Mapped[str | None] = mapped_column(Text)
    embedding: Mapped[list[float] | None] = mapped_column(Vector(1536))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    recommendations: Mapped[list["Recommendation"]] = relationship(back_populates="job")


class Candidate(Base):
    __tablename__ = "candidates"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    full_name: Mapped[str]
    email: Mapped[str | None]
    location: Mapped[str | None]
    headline: Mapped[str | None]
    years_experience: Mapped[float | None]
    primary_skills: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    availability: Mapped[str | None]
    summary: Mapped[str | None]
    embedding: Mapped[list[float] | None] = mapped_column(Vector(1536))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    screenings: Mapped[list["ScreeningSession"]] = relationship(back_populates="candidate")


class ScreeningSession(Base):
    __tablename__ = "screening_sessions"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    candidate_id: Mapped[str] = mapped_column(ForeignKey("candidates.id"))
    job_id: Mapped[str] = mapped_column(ForeignKey("job_requirements.id"))
    transcript: Mapped[dict[str, Any]] = mapped_column(JSON)
    skill_scores: Mapped[dict[str, Any]] = mapped_column(JSON)
    summary: Mapped[str | None]
    confidence: Mapped[float | None]
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    candidate: Mapped[Candidate] = relationship(back_populates="screenings")


class Recommendation(Base):
    __tablename__ = "recommendations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    job_id: Mapped[str] = mapped_column(ForeignKey("job_requirements.id"))
    candidate_id: Mapped[str] = mapped_column(ForeignKey("candidates.id"))
    fit_score: Mapped[float]
    reason_codes: Mapped[list[str]] = mapped_column(ARRAY(String))
    explanation: Mapped[str | None]
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    job: Mapped[JobRequirement] = relationship(back_populates="recommendations")
