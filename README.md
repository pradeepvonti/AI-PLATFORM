# AI Recruitment Agent Platform

An AI-native talent intelligence platform that helps recruitment agencies match the right candidates to every role by pairing multi-agent automation with human recruiter oversight.

## Users & Goals
- **Recruiters:** shorten intake-to-placement time, get ranked shortlists with explainable fit scores, keep candidates engaged.
- **Job seekers:** receive personalized outreach, conversational skill assessments, transparent feedback loops.
- **Agency operations:** maintain data quality, monitor pipeline health, ensure compliance with regional hiring regulations.
- **Clients (hiring managers):** see calibrated slates and structured interview summaries without digging into raw artifacts.

### Core Objectives
1. Automate sourcing and first-round screening while keeping recruiters in control.
2. Continuously learn from outcomes (offers, declines, feedback) to improve matching.
3. Maintain auditability: every recommendation should trace back to structured evidence.
4. Plug into existing ATS/CRM systems instead of forcing migrations.

## Functional Capabilities
1. **Requirement Intake Agent** – converses with recruiters to clarify role context, must-haves, compensation, and hidden preferences; outputs structured job requirement cards.
2. **Talent Graph Builder** – unifies ATS exports, public profiles (LinkedIn, GitHub), coding assessments, and resumes into a normalized candidate object plus embeddings for semantic search.
3. **Sourcing Agent** – runs hybrid retrieval (symbolic filters + vector search) to assemble long-lists, deduplicates per agency policies, and scores baseline fit.
4. **Conversational Screening Agent** – reaches out via preferred channels (email, WhatsApp, voice) to validate interest, availability, and technical depth using adaptive interview scripts.
5. **Technical Evaluation Agent** – conducts code challenges or system-design chats; uses secure sandboxes/grading rubrics; produces skill confidence scores with evidence snippets.
6. **Ranking & Recommendation Agent** – fuses hard constraints, interview outcomes, cultural indicators, and recruiter feedback to output a prioritized slate with reason codes.
7. **Recruiter Cockpit** – a web console where humans review agent findings, override rankings, schedule interviews, and push top profiles to clients.
8. **Learning Loop** – captures eventual outcomes (offer/decline, client feedback) to retrain scoring models and update talent-graph features.

## Architecture Overview
```
Channels (Recruiter UI, Candidate chat/voice, ATS webhooks)
        │
        ▼
API Gateway & Auth ──▶ Event Bus / Workflow Orchestrator
                          │
            ┌─────────────┼─────────────────────────┐
            ▼             ▼                         ▼
   Requirement Agent  Sourcing Agent        Interview/Screen Agents
            │             │                         │
            └─────▶ Talent Graph & Vector DB ◀──────┘
                          │
                   Ranking Agent
                          │
                     Recruiter Cockpit
                          │
                    Client Delivery APIs
```

### Component Stack
- **Experience layer:** React/Next recruiter portal, candidate chat (Botpress/Rasa), voice via Twilio + speech-to-text.
- **API & orchestration:** FastAPI/Node backend, LangGraph/AutoGen/Swarm for agent routing, Temporal or AWS Step Functions for long-running workflows.
- **Data layer:** PostgreSQL for system-of-record, OpenSearch or Pinecone for vector search, S3/Lakehouse (Delta/BigQuery) for historical data, Redis for session state.
- **AI models/tools:** Mix of proprietary (OpenAI, Anthropic) and open-weight models (Llama, Mixtral) chosen per task; retrieval-augmented prompts with guardrails; code-eval sandboxes (Code Interpreter, custom Docker).
- **Integrations:** ATS (Greenhouse, Lever), CRMs, coding platforms (HackerRank), calendars, background-check APIs.
- **Observability & trust:** Structured logging (ELK), tracing (OpenTelemetry), bias/fairness dashboards, consent tracking.

## Data & AI Workflow
1. **Ingestion:** Resumes, ATS exports, interaction transcripts land in an object store; ETL normalizes into candidate profiles + embeddings.
2. **Requirement parsing:** Intake agent uses LLMs plus knowledge graphs to convert recruiter conversations into structured JSON schemas for downstream filtering.
3. **Retrieval:** Hybrid search (BM25 + vector) selects candidates; scoring blends feature weights learned from historical placements.
4. **Screening conversations:** Dialogue agent uses state machines + LLM reasoning to probe skills; transcripts are summarized into skill rubrics.
5. **Technical validation:** Coding agent spins up per-session containers, runs unit tests, and evaluates reasoning with rubric prompts.
6. **Ranking & explainability:** Multi-objective optimizer produces ranked slates; explanations cite interview evidence, resume highlights, and code results.
7. **Feedback loop:** Recruiter edits and final placement outcomes are logged to update models and highlight drift or bias.

## User Journeys
- **Recruiter:** Logs into cockpit → launches intake chat → receives candidate slate → reviews evidence cards → shares top profiles with clients → tracks interview outcomes.
- **Candidate:** Receives outreach → converses with screening agent (text/voice) → optionally completes coding exercise → gets personalized feedback or next steps.
- **Agency ops:** Monitors dashboards for SLA breaches, data freshness, compliance alerts (GDPR consent, EEOC reporting).

## Success Metrics
- Time from requirement intake to first qualified slate.
- Percentage of candidate outreach that converts to engaged conversations.
- Offer-to-accept ratio per recruiter and per client.
- Model precision/recall on historical placements, bias metrics across demographics.
- Recruiter satisfaction (NPS) with agent recommendations and explanations.

## Implementation Roadmap
1. **Phase 0 – Foundations (2–3 weeks):** Connect to ATS data, stand up data lake + vector DB, build intake agent prototype, establish security/compliance baselines.
2. **Phase 1 – Intelligent Sourcing (4–6 weeks):** Ship talent graph, sourcing agent, and basic recruiter cockpit with ranked lists; integrate feedback capture.
3. **Phase 2 – Conversational Screening (6–8 weeks):** Launch candidate-facing agents (multilingual), add voice + coding assessments, enforce guardrails.
4. **Phase 3 – Continuous Learning (ongoing):** Automate retraining pipelines, add personalization per recruiter, expand to client-facing portals and analytics.

## Risks & Mitigations
- **Data privacy/compliance:** Implement consent tracking, regional data residency, and redact PII in training corpora.
- **AI hallucinations/bias:** Use retrieval grounding, human-in-loop approvals, and bias audits before deployments.
- **Tool/API drift:** Version connectors, add synthetic monitoring, fall back to manual workflows if integrations fail.
- **Adoption resistance:** Provide explainable scoring, audit trails, and quick override controls so recruiters trust agent outputs.

## Monorepo Layout
```
apps/cockpit         – Next.js recruiter UI (pnpm)
services/api         – FastAPI backend with Postgres/pgvector + agent services (Poetry)
services/workflows   – Temporal workers for sourcing/screening orchestration
docs/                – Architecture, data schema, project plan
infrastructure/      – Terraform IaC modules (network, database)
prototype/           – Legacy sandbox (kept for reference)
```

## Getting Started
1. **Frontend:** `cd apps/cockpit && pnpm install && pnpm dev`
2. **API:** `cd services/api && poetry install && poetry run uvicorn ai_platform_api.main:app --reload`
3. **Workflows:** `cd services/workflows && poetry install && poetry run python -m ai_platform_workflows.worker`

Ensure Postgres/pgvector and Temporal are running locally; configure environment variables via `services/api/.env`.
