# Prototype Instructions

This Python prototype demonstrates how requirement intake and sourcing/ranking agents could work end-to-end.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn pydantic
```

## Run API
```bash
uvicorn prototype.api.main:app --reload
```

## Example
1. `POST /jobs/intake` body: `"Need senior Python engineer with LLM ops experience in SF"`
2. Copy returned `job_id`
3. `GET /jobs/{job_id}/recommendations` to receive sample ranked candidates
