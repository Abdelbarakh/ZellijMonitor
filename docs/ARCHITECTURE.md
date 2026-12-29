# Architecture and system design

## Scope and user

An AI engineer or student needs to explore simulated agent events and reason about latency, token volume, outcomes and cost. No live integrations are necessary to verify the workflow.

## Module contracts

- Event: immutable typed metadata with timestamp, known agent/tool/outcome, bounded numerical fields.
- Pricing: illustrative input/output USD per million values; validates costs.
- EventRepository: append, list, clear, in-memory SQLite initialized per browser session. Evicts oldest insertion when the capacity is exceeded.
- Monitor: accepts an allowlisted metadata mapping, validates via Event, discards unrecognized keys before repository access.
- summarize: pure aggregate function using nearest-rank p95. Empty collections return zero counts and latency.
- filter_events: exact matching across agent, tool and outcome.
- app.py: UI only, form validation feedback through typed controls, filter and display. No tool dispatch or execution.

## Data flow

Browser widgets → typed event metadata → Monitor → Event validation → parameterized SQLite → filters → summary/charts. User rates are independent display assumptions and do not change original events.

## Design decisions

A modular monolith is sufficient for a one-person educational workflow. SQLite provides a bounded schema and simple SQL transactions without external infrastructure. OOP is used where invariants and state warrant it; aggregation and filtering are pure functions. No LLM is needed for arithmetic, filtering or deterministic simulation. Native Streamlit light and dark themes reduce custom state and CSS. Color alone is not used for outcomes; labels remain visible.

## Future integration

A production SDK would need authenticated ingestion, strict tenant boundaries, a separate persistence model, metric definitions, resource quotas, redaction policies, audit trails, data deletion policies and robust concurrency. These are non-goals for this release.

## Data flow

```mermaid
flowchart LR
  A[Synthetic metadata] --> B[Allowlisted validation]
  B --> C[Bounded session storage]
  C --> D[Aggregates and filters]
  D --> E[Dashboard and export]
```
