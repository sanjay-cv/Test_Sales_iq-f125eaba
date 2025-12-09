# Agentic Workflow Platform

## Overview

The Agentic Workflow Platform is an ontology-driven orchestration solution for enterprise process automation with human oversight, leveraging agent-based AI, compliance controls, and a central property/knowledge graph. It supports full workflow automation, exception handling, RBAC/SSO, audit logging, and robust integration with legacy and CRM systems.

## Key Features
- Modular, agentic automation workflows
- Human-in-the-loop escalation for exception/low-confidence cases
- Audit log and full traceability for compliance (SOC2/ISO-ready)
- Neo4j (ontology/graph), PostgreSQL (state/catalog)
- LangGraph-managed agent orchestration
- RBAC/SSO, OAuth2/JWT for authentication
- React/Next.js frontend with role-aware dashboards
- Pytest-based test coverage (unit, API, integration)
- Health checks, monitoring, and kill switch

## Setup Guide

### 1. Backend (FastAPI)

```sh
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Edit configs as needed
alembic upgrade head  # Apply database migrations
uvicorn app.main:app --reload
```

### 2. Frontend (Next.js)

```sh
cd frontend
npm install
cp .env.local.example .env.local  # Edit configs as needed
npm run dev
```

### 3. Neo4j Database
- See setup notes in `backend/neo4j_migrations/README.md`.
- Default connection is `bolt://localhost:7687` with `neo4j/neo4j` (change for production).
- Run Cypher migrations in `backend/neo4j_migrations/` via Neo4j Browser or programmatic tool.

### 4. Running Tests

```sh
cd backend
pytest
cd ../frontend
npm run test
```

## RBAC Roles
- OperationsManager
- ProcessAnalyst
- AgentIntegrator
- EndUser
- ComplianceOfficer

## Security and Compliance
- JWT with role/tenant in claims
- TLS 1.3 recommended everywhere
- Secrets via environment or Vault

## API Specification
See OpenAPI docs at `/docs` when API server is running. Key routes are described in `docs/api_specification.md`.

## Contact
admin@yourco.com
