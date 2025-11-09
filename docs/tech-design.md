# AI Recruitment Agent Platform – Technical Design

## 1. System Context
- **Actors:** Recruiters, candidates, client hiring managers, agency operations staff, third-party systems (ATS, CRMs, coding platforms), foundation model providers.
- **Top-level services:**
  1. Recruiter Cockpit (web) & Intake Assistant (chat/voice)
  2. Candidate Engagement Channels (email, WhatsApp, voice)
  3. API Gateway & Identity Provider
  4. Workflow Orchestrator & Agent Runtime
  5. Talent Graph (operational data store + vector search)
  6. Analytics/Lakehouse + ML pipelines
  7. Integrations Hub (ATS/CRM connectors)

```
Users ─▶ Cockpit (Next.js) ─▶ API Gateway (FastAPI) ─▶ Orchestrator (Temporal/LangGraph)
                                               │
                    Integrations Hub ◀─────────┼──────────▶ Talent Graph (Postgres + Vector DB)
                                               │
 Candidate Channels ─▶ Screening Agents ───────┘──────▶ Storage/Lakehouse + Observability
```

## 2. Module Responsibilities
| Module | Responsibilities | Key Tech |
| --- | --- | --- |
| Recruiter Cockpit | Authentication, requirement intake UI, reviewing slates, pushing to clients | Next.js/React, tRPC/GraphQL |
| Candidate Interaction Layer | Conversational outreach, scheduling, coding challenges | Botpress/Rasa + Twilio + custom FastAPI services |
| API Gateway | OAuth/JWT auth, RBAC, rate limiting, audit logging | FastAPI + Hydra/Keycloak |
| Orchestrator | Long-running workflows, agent routing, retries | Temporal, LangGraph (LLM tool calling), Redis task queues |
| Agent Services | Requirement interpreter, sourcing agent, screening agent, evaluation agent, ranking agent | Python services w/ LangChain, semantic cache |
| Talent Graph | Candidate/job schema, feature store, embeddings | PostgreSQL, pgvector/OpenSearch, Feast |
| Data Lake & ML Ops | Raw data storage, ETL, labeling, retraining | S3 + Delta Lake, dbt, Airflow, MLflow |
| Observability & Guardrails | Traces, metrics, bias monitoring, PII redaction | OpenTelemetry, Prometheus/Grafana, Presidio |

## 3. Workflows

### 3.1 Requirement Intake to Talent Graph
1. Recruiter describes role via cockpit or chat.
2. Intake Agent (LLM with structured prompting) extracts fields: title, stack, experience, soft skills, comp ranges.
3. Validation rules enforce completeness; ambiguous fields trigger follow-up questions.
4. Structured job card persisted in Postgres (`jobs` table) and vectorized embeddings stored in Pinecone/OpenSearch for similarity with past roles.

### 3.2 Candidate Sourcing
1. Event `job.created` triggers Sourcing Workflow.
2. Talent Graph builder fetches candidate vectors + filters (location, skills, seniority).
3. Hybrid retrieval (SQL filters + ANN search) produces longlist.
4. Deduplication agent enforces agency/client constraints (cooling periods, exclusivity).
5. Baseline fit score computed using learned model (e.g., XGBoost/LightGBM) combining structural features and semantic similarity.

### 3.3 Conversational Screening
1. Outreach agent selects best channel/time; uses templated prompts plus personalization tokens.
2. Candidate replies channeled to Screening Agent (LLM state machine) that asks clarifying questions, records availability, verifies stack knowledge.
3. Each conversation summarized, skill assertions linked to evidence (message references) and saved to `candidate_interactions`.
4. If technical validation required, Evaluation Agent launches coding sandbox session; results + logs attached to candidate record.

### 3.4 Ranking & Recommendation
1. Ranking agent aggregates hard constraints (visa, salary) with soft signals (skill confidence, cultural indicators).
2. Multi-objective optimizer (e.g., constrained linear programming or reinforcement learning policy) outputs top-N slate with reason codes.
3. Recruiter reviews via Cockpit, can override ordering; overrides stored for learning loop.
4. Approved slate pushed to client via secure shareable portal or ATS sync.

### 3.5 Learning Loop
1. Outcomes (interviews, offers, declines) fed back from ATS via webhooks.
2. Feature store updates candidate/job embeddings and training datasets.
3. Model monitoring detects drift or bias; triggers retraining pipelines via MLflow.

## 4. Technology Decisions & Guardrails
- **Foundation models:** Use managed APIs (OpenAI GPT-4.1, Anthropic Claude) for reasoning-heavy tasks; fallback to self-hosted Llama/Mistral when latency/cost dictates.
- **Prompt safety:** Template versioning, retrieval grounding (job description, candidate data), and automatic hallucination checks with discriminators.
- **Data privacy:** All PII encrypted at rest (KMS) and in transit (TLS); consent metadata stored per candidate region; automated data retention policies.
- **Scalability:** Stateless API layer behind ALB; workflow workers auto-scale via KEDA; vector DB sharded by agency/client to maintain data residency boundaries.
- **Compliance:** Audit logging for every recommendation; fairness dashboards sample outcomes by demographic attributes; SOC 2 controls baked into infra-as-code (Terraform).

## 5. Deployment View
- **Environments:** Dev (shared), Staging (per agency beta), Prod (multi-tenant), with isolated VPCs.
- **CI/CD:** GitHub Actions -> container build (Docker) -> image scan -> deploy via ArgoCD/EKS.
- **Secrets:** Vault/Parameter Store; per-agent API keys rotated automatically.

### 5.1 MVP ATS Integration Blueprint
| ATS | Priority Use Cases | Required Endpoints/APIs | Auth & Notes |
| --- | --- | --- | --- |
| Greenhouse | Pull job reqs, candidates, interview feedback; push recommendations back | Harvest API: `GET /jobs`, `GET /prospects`, `GET /candidates/{id}`, `POST /applications/{id}/activity`; Web Hooks for candidate stage changes | HTTP Basic using API key; IP-allowlisting per Harvest docs; need webhook signing secret validation |
| Lever | Sync postings & opportunities, mirror notes, ingest outcome events | REST API: `GET /postings`, `GET /opportunities`, `POST /opportunities/{id}/notes`; Webhooks for opportunity stage transitions | OAuth 2.0 with agency-owned integration user; refresh tokens stored in Vault; enforce rate-limit backoff |
| Bullhorn | Access legacy candidate/contact data, update submissions, receive placement status | REST API: `GET /entity/Candidate`, `GET /entity/JobOrder`, `PUT /entity/Submission`, Event Subscriptions for placement updates | OAuth 2.0 + Bullhorn session tokens (requires login + refresh flow every 9 minutes); maintain connector worker with token cache |

- **Connector Patterns:** Each connector runs as a Temporal workflow polling APIs plus webhook receivers for low-latency updates; data normalized through integration adapters before landing in Talent Graph ingestion topics.
- **Security:** Store per-connector credentials in dedicated secrets engines; audit every API call with actor/context metadata for compliance.

### 5.2 Pilot Scope Decisions (US Consulting Cohort)
- **ATS footprint:** Pilot agencies confirmed on Greenhouse, Lever, and Bullhorn only. Any additional connectors (Bullhorn One, JobDiva, Workday) move to the post-MVP backlog with discovery tickets to capture API coverage.
- **Outreach channels & languages:** Candidate engagement limited to U.S. market; default channels are email + SMS (Twilio) and optional recruiter-triggered voice calls. English is required baseline with optional Spanish responses handled via translation middleware; no additional localization until new geos enter the program.
- **Explainability artifacts:** Recruiter Cockpit will render interactive evidence cards (skill overlap, conversation snippets, code results) plus one-click PDF export for client-ready briefs; this informs UX scope and document-generation service requirements.
- **Data residency:** All pilot tenants live in us-east AWS regions with encrypted backups in us-west; EU/UK residency needs deferred until expansion.
- **Upcoming connector discovery:** Workday + JobDiva evaluation workshop booked for Week 12 with integrations, product, and sales to size API coverage and prioritize post-MVP backlog.

## 6. Open Questions
1. What KPIs should govern future multilingual rollouts beyond English/Spanish once we enter non-US markets?

## 7. Recruiter Cockpit UX (Search Launchpad)
- **Hero ribbon:** Mirror the reference UI’s high-level program banner by showing the agency/client context (e.g., “Backend Hiring Sprint | Client X” with calendar of interview week). Tabs let recruiters flip between `Pre-req`, `Pipeline`, `Interviews`, `Offers`.
- **Left column (supporting widgets):**
  - *Team card* surfaces assigned recruiter/AE + agent personas ready to assist (replacing “Teaching Team”).
  - *Participants card* lists active hiring managers/candidates online; clicking opens chat threads.
  - *Documents carousel* houses requirement brief, compliance checklist, and candidate scorecard templates.
- **Center column (workflow tiles):**
  - Each tile represents an AI-assisted action similar to the “Personalized reading/AI Builder” cards: e.g., “Clarify requirement”, “Launch sourcing run”, “Review screening summaries”, each showing time estimate and CTA (“Read”, “Start”).
  - Recruiters kick off search by selecting “Launch sourcing run,” which opens the intake agent modal pre-populated with client context; results stream back into the same timeline.
- **Right column (agent feed):**
  - Embed asynchronous video/avatar updates from lead recruiter or virtual advisor (like the reference video card) to share market insights.
  - Below, maintain discussion thread where agents/humans post status notes; include quick reaction counters to prioritize tasks.
- **Global actions:** Top-right profile menu for user settings and notification bell; floating chat button connects to live agent assistant.
- **Implementation notes:** Build layout with responsive CSS grid (3 columns on desktop, stack on mobile); reuse design tokens from reference (soft neutrals, rounded cards). Connect CTAs to orchestration APIs so recruiters can initiate agent workflows without leaving the dashboard.
