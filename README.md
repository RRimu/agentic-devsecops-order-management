# Agentic DevSecOps Training Application (Python 3.14)

A small FastAPI Order Management API for demonstrating five Harness pipelines through the
Harness graphical Pipeline Studio. The application uses in-memory storage for training only.

## Requirements
- Python 3.14 (Windows 64-bit supported)
- Docker Desktop (optional for local container testing)

## Run on Windows PowerShell
```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs

## Validate
```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\mypy.exe app
```

## Docker
```powershell
docker build -t order-management-api:1.0.0 .
docker run --rm -p 8000:8000 order-management-api:1.0.0
```

## APIs
- GET `/`
- GET `/health`
- GET `/ready`
- POST `/orders`
- GET `/orders`
- GET `/orders/{order_id}`
- PATCH `/orders/{order_id}/status`

## Harness pipeline mapping
1. Intelligent PR Validation: clone, install, lint, type-check, test, code review and security triage.
2. Secure Build and Push: build image, scan, analyse failures, push and publish metadata.
3. Deploy to Dev and QA: deploy the same immutable image, health checks and functional tests.
4. Intelligent Production Deployment: risk assessment, quality gates, human approval, deploy and rollback.
5. Multi-Agent Security Remediation: ingest, normalise, triage, route, propose fix, validate and open PR.

## Training boundaries
- Harness features and entitlements vary by account.
- Sample findings are synthetic, not real vulnerabilities.
- Agent prompt files are instructions, not executable agents.
- Keep merge, remediation write actions and production deployment behind human approval.
- Never commit credentials or API keys.
