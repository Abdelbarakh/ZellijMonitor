# ZellijMonitor — engineering case study

**Reason about agent telemetry and costs without executing a real agent.**

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijmonitor/) · [Browser edition](https://abdelbarakh.github.io/ZellijMonitor/app/) · [Source at reviewed revision](https://github.com/Abdelbarakh/ZellijMonitor/tree/c47eb3ac9d19e77e7abfa6804aede837065448a6)

## Problem and requirements

An engineer designing an agent workflow needs to understand latency, outcome and token-volume metrics before integrating a live telemetry SDK.

Accept bounded metadata, filter events, compute documented aggregates and illustrative costs, avoid storing raw prompts or tool arguments.

## Proposed solution and scope

A session telemetry workbench validates allowlisted synthetic event records and computes deterministic dashboard aggregates.

Both browser edition and local app are synthetic telemetry playgrounds. The browser does not connect to a real agent or billing provider; local storage uses SQLite. No executed tools.

## My contribution — evidence and boundaries

The public repository is maintained under the Abdelbarakh account; reviewed commit history contains commits attributed to that account. The implementation and engineering records linked here are the verifiable portfolio contribution. The exact division of human-written, AI-assisted or other work is not independently established; no claim of sole authorship or enterprise deployment is made. [Commit history](https://github.com/Abdelbarakh/ZellijMonitor/commits/main) · [Reviewed source](https://github.com/Abdelbarakh/ZellijMonitor/tree/c47eb3ac9d19e77e7abfa6804aede837065448a6).

## Architecture

**Stack:** Python · Streamlit · SQLite · pytest.

```mermaid
flowchart LR
 A[Synthetic metadata] --> B[Allowlisted validation]
 B --> C[Bounded session storage]
 C --> D[Filters aggregates]
 D --> E[Dashboard and export]
```

[Detailed architecture](ARCHITECTURE.md)

## Key engineering decisions and alternatives

- Metadata allowlist rather than storing prompt and response content.
- Pure aggregates instead of model calls; configurable illustrative prices instead of treating estimates as billing.
- Bounded buffer rather than unbounded history.

These are observable design tradeoffs from the implementation and documentation, not a reconstruction of undocumented historical decision meetings.

## Implementation and technical challenges

`src/models.py` validates immutable event metadata and pricing; `src/repository.py` evicts oldest records at capacity; `src/service.py` defines filtering, nearest-rank p95 and seeded scenarios.

- Seeded 48-event scenario and filterable event history
- Nearest-rank p95 latency, token volume and editable cost assumptions
- Metadata allowlist and 1,000-event SQLite buffer

## Results and reproducibility

22 tests passed; 98/100 src lines covered (98.00%). Browser smoke workflow passed. No live telemetry, real provider costs or load benchmark.

Evidence: [Engineering workflow run](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52434870639) · [Application CI run](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52434870793) · [Engineering details](ENGINEERING.md). These are scoped recorded results, not customer or production outcomes. A passing test does not prove security or complete application coverage. No claimed adoption, revenue or time savings.

To reproduce, clone the repository, use the reviewed revision above and execute from its root in an isolated environment. No private credentials or external sends are required for these checks.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m streamlit run app.py
```

Use synthetic examples and non-confidential input. Optional network-dependent functionality is outside offline test guarantees.

## Known limitations and security considerations

Simulated event timing and illustrative pricing only. No authentication, production retries or telemetry collection SDK. Documented dependency audit remains failing.

[Security policy](../SECURITY.md) · [Engineering checks](ENGINEERING.md)

## Future improvements

Authenticated ingestion, redaction and tenant boundaries, measured throughput and integration with consented telemetry. These are proposed improvements, not shipped capabilities.

## Application evidence

![Existing application capture from project repository; synthetic/demo data](../assets/desktop-dark.png)

Existing application capture from the repository. It may show the full local edition rather than the separate browser implementation; it is not production evidence.


## Portfolio QA snapshot — 29 December 2026

Reviewed commit [`ec652a3a2991`](https://github.com/Abdelbarakh/ZellijMonitor/commit/ec652a3a29918ba4e734a3cd636cae0df10887eb). These are observed workflow outcomes for that commit, not a guarantee of current or production reliability.

- [Publish project showcase](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52546183678): **success**.
- [Browser smoke tests](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52546183693): **success**.
- [Engineering quality](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52546183490): **failure**.
- [Tests](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52546183555): **success**.

The coverage/test jobs passed, but the dependency audit reported one known vulnerability in one package. The audit remains a failing gate; package identity and fixed version must be verified before remediation.

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijmonitor/) · [Engineering checks](ENGINEERING.md) · [Current Actions](https://github.com/Abdelbarakh/ZellijMonitor/actions)
