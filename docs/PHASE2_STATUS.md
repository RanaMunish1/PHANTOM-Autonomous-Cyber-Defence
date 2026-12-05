# PHANTOM v0.2 — Phase 2

## Objective
Build a reproducible, defensive cyber-event analysis platform using Python, Go, Rust, TypeScript, and PostgreSQL.

## Services
- API: event validation, persistence, correlation, and alert endpoints.
- Collector: synthetic telemetry generation only.
- Risk engine: bounded, deterministic risk scoring.
- Console: read-only analyst dashboard.
- Database: PostgreSQL.

## Safety boundaries
- Synthetic events only in the included collector.
- No exploit execution or credential collection.
- No persistence or host modification.
- No automatic disruptive response actions.
- Analyst review is required before any real-world response.

## Acceptance criteria
1. Docker Compose configuration validates.
2. Python, Go, and Rust tests pass.
3. TypeScript production build succeeds.
4. Every service exposes a health endpoint.
5. Synthetic events can be ingested, stored, correlated, and displayed.
6. Existing v0.1 files remain preserved until migration is reviewed.

## Research evaluation
Measure precision, recall, F1, false-positive rate, throughput, and p50/p95 latency on versioned, labelled synthetic scenarios. Do not claim experimental results before running the experiments.

## Status
Implementation in progress. This document does not claim that the v0.2 stack is already runnable or tested.
