# AI Platform Workflows

Temporal workers that orchestrate intake → sourcing → screening → ranking pipelines. Workers consume API events, call LLM-powered agents, and push updates back to the recruiter cockpit.

## Run Worker
```bash
poetry install
poetry run python -m ai_platform_workflows.worker
```

Configure Temporal target + API host via environment variables before starting the worker.
