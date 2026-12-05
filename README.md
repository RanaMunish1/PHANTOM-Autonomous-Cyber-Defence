# PROJECT PHANTOM — Autonomous Cyber Defence

PHANTOM is a defensive, research-oriented security event correlation platform. This initial implementation provides a reproducible local lab, a Python event API, a Go telemetry simulator, a Rust risk-scoring library, and a TypeScript analyst console.

> **Safety boundary:** PHANTOM is designed for authorised defensive monitoring and synthetic lab events. The included collector generates synthetic events only. Response actions are recommendations; no host isolation, account changes, or other disruptive actions are performed.

## Architecture

```text
Go synthetic telemetry producer
            |
            v
     Python FastAPI API  ----> PostgreSQL
            |
            v
   Explainable correlation engine
            |
            v
       Analyst console
```

Rust contains a deterministic risk-scoring component. The Python service currently includes a pure-Python fallback so the full stack runs before the Rust extension is wired into the API.

## Quick start

Requirements: Docker Engine + Docker Compose.

```bash
docker compose up --build
```

Then open:
- API health: http://localhost:8000/health
- API docs: http://localhost:8000/docs
- Analyst console: http://localhost:5173

To stop:

```bash
docker compose down
```

To remove the local database volume too:

```bash
docker compose down -v
```

## Send a synthetic event

```bash
curl -X POST http://localhost:8000/events \
  -H "Content-Type: application/json" \
  -d '{
    "source": "phantom-lab",
    "event_type": "authentication_failure",
    "severity": 2,
    "asset": "lab-workstation-01",
    "principal": "analyst-demo",
    "timestamp": "2026-12-04T12:00:00Z",
    "attributes": {"source_ip": "192.0.2.10"}
  }'
```

Send several related events for the same asset/principal within the correlation window to create a correlated alert. The IP range `192.0.2.0/24` is reserved for documentation and is used here as harmless sample data.

## Research direction

Initial hypothesis: temporal correlation of individually low-severity events can improve prioritisation of multi-stage activity while retaining explainable evidence.

Planned evaluation:
- Precision, recall, F1 and false-positive rate on labelled synthetic scenarios
- Time-to-detection
- Throughput and p50/p95 processing latency
- Ablation: individual rules vs temporal correlation
- Reproducibility: fixed seeds, versioned scenarios and documented configuration

Do not describe results as research findings until experiments have actually been run and reported.

## Repository layout

- `services/api`: FastAPI ingestion and alert API
- `services/collector`: Go synthetic event producer
- `services/risk-engine`: Rust deterministic risk scoring
- `apps/console`: TypeScript analyst console
- `experiments`: scenario definitions and evaluation notes
- `docs`: architecture and security model
- `tests`: API and correlation tests

## Current status

This is **Milestone 0.1 — reproducible defensive foundation**. It is a working starter implementation, not a claim of autonomous production-grade defence. Authentication, tenant isolation, migrations, signed event provenance, streaming transport, and full Rust/Python FFI integration are future milestones.
