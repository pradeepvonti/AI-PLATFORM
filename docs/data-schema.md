# Canonical Data Model

## 1. Entities Overview
| Entity | Description |
| --- | --- |
| `agency` | Recruitment agency metadata, billing info, compliance settings |
| `client` | End-company context, preferences, contracts |
| `job_requisition` | Structured job card captured from intake agent |
| `candidate` | Unified talent profile aggregated from ATS/resume/social |
| `candidate_profile_version` | Snapshot history of normalized candidate data |
| `interaction` | Conversations, assessments, interviews with candidates |
| `screening_session` | Conversational screening transcripts + scoring |
| `technical_assessment` | Coding/system design exercise metadata & results |
| `recommendation` | Rank-ordered slate entries with explanations |
| `outcome_event` | Downstream events (interview scheduled, offer, reject) |
| `consent_record` | Legal basis, jurisdiction, expiration for PII processing |

## 2. Relational Schema (PostgreSQL)

### 2.1 Core Tables
```sql
CREATE TABLE agency (
  id UUID PRIMARY KEY,
  name TEXT NOT NULL,
  region TEXT,
  settings JSONB,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE client (
  id UUID PRIMARY KEY,
  agency_id UUID REFERENCES agency(id),
  name TEXT NOT NULL,
  industry TEXT,
  ats_external_id TEXT,
  preferences JSONB,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE job_requisition (
  id UUID PRIMARY KEY,
  client_id UUID REFERENCES client(id),
  title TEXT,
  level TEXT,
  employment_type TEXT,
  location TEXT,
  salary_range JSONB,
  must_have_skills TEXT[],
  nice_to_have_skills TEXT[],
  embeddings VECTOR(1536),
  status TEXT CHECK (status IN ('draft','open','closed','on_hold')),
  metadata JSONB,
  created_by UUID,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE candidate (
  id UUID PRIMARY KEY,
  agency_id UUID REFERENCES agency(id),
  full_name TEXT,
  primary_email TEXT UNIQUE,
  phone TEXT,
  location TEXT,
  years_experience NUMERIC(4,1),
  headline TEXT,
  source ENUM('ats','referral','public','event'),
  resume_url TEXT,
  current_company TEXT,
  current_role TEXT,
  consent_status TEXT,
  embeddings VECTOR(1536),
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE candidate_profile_version (
  id UUID PRIMARY KEY,
  candidate_id UUID REFERENCES candidate(id),
  effective_from TIMESTAMPTZ,
  normalized_profile JSONB,
  skills JSONB,
  certifications JSONB,
  last_verified_at TIMESTAMPTZ,
  hash TEXT
);
```

### 2.2 Interactions & Assessments
```sql
CREATE TABLE interaction (
  id UUID PRIMARY KEY,
  candidate_id UUID REFERENCES candidate(id),
  channel TEXT CHECK (channel IN ('email','sms','whatsapp','voice','portal')),
  direction TEXT CHECK (direction IN ('inbound','outbound')),
  content TEXT,
  content_vector VECTOR(1024),
  sentiment_score NUMERIC(3,2),
  metadata JSONB,
  occurred_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE screening_session (
  id UUID PRIMARY KEY,
  candidate_id UUID REFERENCES candidate(id),
  job_id UUID REFERENCES job_requisition(id),
  transcript JSONB,
  skill_scores JSONB,
  availability TEXT,
  agent_version TEXT,
  summary TEXT,
  confidence NUMERIC(3,2),
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE technical_assessment (
  id UUID PRIMARY KEY,
  candidate_id UUID REFERENCES candidate(id),
  job_id UUID REFERENCES job_requisition(id),
  assessment_type TEXT,
  prompt TEXT,
  artifacts JSONB,
  unit_test_results JSONB,
  rubric_scores JSONB,
  evaluator_agent_version TEXT,
  status TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);
```

### 2.3 Recommendations & Outcomes
```sql
CREATE TABLE recommendation (
  id UUID PRIMARY KEY,
  job_id UUID REFERENCES job_requisition(id),
  candidate_id UUID REFERENCES candidate(id),
  rank INT,
  fit_score NUMERIC(4,3),
  reason_codes TEXT[],
  explanation TEXT,
  overrides JSONB,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE outcome_event (
  id UUID PRIMARY KEY,
  recommendation_id UUID REFERENCES recommendation(id),
  event_type TEXT CHECK (event_type IN ('interview_scheduled','interview_feedback','offer','offer_declined','offer_accepted','rejected')),
  payload JSONB,
  occurred_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE consent_record (
  id UUID PRIMARY KEY,
  candidate_id UUID REFERENCES candidate(id),
  jurisdiction TEXT,
  legal_basis TEXT,
  granted_at TIMESTAMPTZ,
  expires_at TIMESTAMPTZ,
  revoked_at TIMESTAMPTZ,
  metadata JSONB
);
```

## 3. Analytical/Lakehouse Layer
- **Bronze:** raw resumes, ATS exports, transcripts stored as Parquet/JSON with minimal transformations.
- **Silver:** normalized tables mirroring Postgres schema but partitioned by agency_id and date for scalable queries.
- **Gold:** feature views for ML (candidate_skill_vector, recruiter_behavior_features) managed via Feast or dbt.

## 4. Feature Store Examples
| Feature View | Keys | Features |
| --- | --- | --- |
| `candidate_skill_profile` | `candidate_id` | skill_embedding, top_skills, recency_score |
| `job_fit_features` | `candidate_id`, `job_id` | cosine_similarity, constraint_satisfy_flag, seniority_gap |
| `candidate_engagement_features` | `candidate_id` | outreach_response_rate, avg_response_time, sentiment_mean |

## 5. Data Contracts & APIs
- **ATS Webhook Contract:** `{ event_type, candidate_external_id, job_external_id, payload }`
- **Recommendation API:** `POST /v1/jobs/{job_id}/recommendations` returns ordered list with `fit_score`, `explanations`, `evidence_refs`.
- **Audit Logs:** append-only table capturing `actor_id`, `action`, `object_type`, `diff`, `timestamp`.

## 6. Governance Considerations
- Pseudonymize candidate identifiers in analytical layers.
- Maintain lineage via OpenMetadata/Amundsen to trace source-to-consumption.
- Automated schema diff alerts to ensure downstream agents stay compatible.
