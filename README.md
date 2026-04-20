# IOC Hunting Response Lab

> A threat-hunting lab that correlates IOC feeds with synthetic endpoint, authentication, and network telemetry and produces containment-oriented findings.

## What it does
This project simulates a junior analyst hunting workflow. It ingests IOC feeds, scans normalized telemetry, matches suspicious indicators across different log types, applies simple severity scoring, and generates a report with containment recommendations.

## Why I built it
I wanted a repo that shows security operations reasoning beyond static dashboards or scanner output. The focus is on IOC handling, telemetry review, analyst prioritization, and clear response guidance.

## Core features
- IOC feed ingestion from JSON fixtures
- Correlation against endpoint, authentication, and network-style logs
- Matching for IPs, domains, usernames, and hashes
- Severity scoring and containment recommendations
- Markdown and JSON reporting
- CLI execution with deterministic sample data
- Unit tests and GitHub Actions CI

## Architecture
```mermaid
flowchart LR
  A[IOC feeds] --> B[Correlation engine]
  C[Endpoint/Auth/Network logs] --> B
  B --> D[Severity scoring]
  D --> E[Containment recommendations]
  E --> F[Markdown + JSON reports]
```

## Repository structure
```text
ioc-hunting-response-lab/
├── engine/
│   ├── ingest.py
│   ├── match.py
│   ├── score.py
│   ├── report.py
│   └── main.py
├── sample_data/
│   ├── iocs/
│   └── logs/
├── tests/
├── docs/hunt-overview.svg
├── Dockerfile
├── requirements.txt
└── .github/workflows/ci.yml
```

## Sample output

![IOC hunt overview](docs/hunt-overview.svg)

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m engine.main --ioc-dir sample_data/iocs --log-dir sample_data/logs --output-dir reports
```

Generated outputs:
- `reports/latest_findings.json`
- `reports/latest_summary.json`
- `reports/latest_report.md`

## Docker
```bash
docker build -t ioc-hunting-response-lab .
docker run --rm ioc-hunting-response-lab
```

## Current status
- Implemented:
  - IOC ingestion
  - multi-log matching
  - severity scoring
  - containment recommendation logic
  - report generation
  - tests and CI
- Still to build:
  - richer enrichment metadata
  - false-positive suppression
  - interactive analyst UI
- Stretch work:
  - Sigma-style rule adapters
  - STIX/TAXII-like IOC feed import
  - timeline view for correlated events

## Interview-safe claims
- Built a threat-hunting lab that matches IOC feeds against synthetic endpoint, authentication, and network telemetry and prioritizes findings for analyst review.
- Added scoring, containment recommendations, and report generation to simulate detection-to-response workflow in a junior SOC context.

## Limitations
- Uses synthetic logs and local feed fixtures.
- Does not claim real SIEM integration or production threat-hunting coverage.
- The scoring model is intentionally simple and transparent.
