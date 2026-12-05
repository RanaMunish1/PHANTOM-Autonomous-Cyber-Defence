# Architecture

## Components

1. **Go collector:** emits explicitly synthetic events into the local API. A future adapter may consume authorised operating-system or network telemetry.
2. **Python API:** validates events, persists them, and runs deterministic correlation rules.
3. **Rust risk engine:** standalone deterministic score calculation with bounded inputs.
4. **TypeScript console:** read-only analyst view of alerts and event evidence.
5. **PostgreSQL:** durable event and alert storage.

## Trust boundaries

- The collector-to-API boundary is untrusted input.
- API validation bounds severity and field lengths.
- The console is read-only and does not execute response actions.
- Local Docker credentials are development-only and must be changed before any shared deployment.

## Correlation v0.1

Events are grouped by `(asset, principal)` in a configurable time window. A candidate alert is created when at least three authentication failures occur, or when at least two distinct event types are observed. The alert includes event identifiers and an explanation string.

This deliberately simple baseline is suitable for testing and ablation, not a substitute for a mature detection platform.
