from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .routers import jobs, recommendations

settings = get_settings()

app = FastAPI(title="AI Platform API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jobs.router)
app.include_router(recommendations.router)


@app.get("/healthz")
def healthcheck():
    return {"status": "ok", "env": settings.environment}
