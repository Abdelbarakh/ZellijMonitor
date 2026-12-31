<div align="center">
  <img src="assets/monitor.png" width="104" alt="ZellijMonitor original pixel telemetry icon" />
  <h1>ZellijMonitor</h1>
  <p>Agent telemetry, tool-call tracing and cost estimates in an original pixel-inspired operations console.</p>
  <p>
    <img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" />
    <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white" />
    <img alt="License MIT" src="https://img.shields.io/badge/License-MIT-228B62" />
    <img alt="Tests" src="https://github.com/Abdelbarakh/ZellijMonitor/actions/workflows/tests.yml/badge.svg" />
  </p>
</div>

<!-- zellij-ci-status -->
> **Working research preview — CI status (29 Dec 2026).** [Application tests passed](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52431929335); the [live browser demo](https://abdelbarakh.github.io/ZellijMonitor/app/) is available. The **Engineering quality** badge is red because its dependency audit reports **one upstream Pillow 13.0.0 advisory** ([CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9)), not because the application tests or coverage job failed. No patched release was listed at review time. [Exact failing job and technical explanation](docs/ENGINEERING.md#current-ci-status).
<!-- /zellij-ci-status -->

<!-- zellij-language-nav -->
**English** · [العربية](docs/README_ar.md) · [Deutsch](docs/README_de.md) · [Français](docs/README_fr.md) · [हिन्दी](docs/README_hi.md) · [Español](docs/README_es.md) · [Português (Brasil)](docs/README_pt-BR.md) · [简体中文](docs/README_zh-CN.md) · [日本語](docs/README_ja.md) · [한국어](docs/README_ko.md) · [Türkçe](docs/README_tr.md)
<!-- /zellij-language-nav -->

**Case study:** [Engineering case study](docs/CASE_STUDY.md) · [Portfolio overview](https://abdelbarakh.github.io/case-studies/zellijmonitor/)

**Zellij Studio · [Project website](https://abdelbarakh.github.io/ZellijMonitor/)** · [Share feedback](https://github.com/Abdelbarakh/ZellijMonitor/issues)


<!-- technical-navigation:start -->
**Engineering & technical documentation:** [Engineering quality](docs/ENGINEERING.md) · [Architecture & data flow](docs/ARCHITECTURE.md) · [Inline workflow diagram](#architecture) · [Engineering case study](docs/CASE_STUDY.md) · [Threat model](docs/THREAT_MODEL.md) · [CI & build status](https://github.com/Abdelbarakh/ZellijMonitor/actions) · [Tests & verification](#verification)
<!-- technical-navigation:end -->

<!-- platform-access:start -->
## Downloads & quick install

[![Windows: Source](docs/platform-badges/windows.svg)](#quick-start) [![Linux: Source](https://img.shields.io/badge/Linux-Source-555555?style=for-the-badge&logo=linux&logoColor=white)](#quick-start) [![macOS: Source](https://img.shields.io/badge/macOS-Source-555555?style=for-the-badge&logo=apple&logoColor=white)](#quick-start) [![Android: Browser](https://img.shields.io/badge/Android-Browser-21834F?style=for-the-badge&logo=android&logoColor=white)](https://abdelbarakh.github.io/ZellijMonitor/app/) [![iOS: Browser](https://img.shields.io/badge/iOS-Browser-555555?style=for-the-badge&logo=apple&logoColor=white)](https://abdelbarakh.github.io/ZellijMonitor/app/) [![Web: Open](https://img.shields.io/badge/Web-Open-165DAB?style=for-the-badge&logo=googlechrome&logoColor=white)](https://abdelbarakh.github.io/ZellijMonitor/app/)

- **Desktop:** [Run from source](#quick-start) with Python; Windows, Linux and macOS are source-based targets, not published native installers. Compatibility and test coverage vary by OS.
- **Mobile / Web:** [Open the browser edition](https://abdelbarakh.github.io/ZellijMonitor/app/) on Android, iPhone/iPad or desktop. The browser edition is not a native APK or iOS app; see the project limitations below.

![Google Play: Not listed](https://img.shields.io/badge/Google%20Play-Not%20listed-666666?style=for-the-badge&logo=googleplay&logoColor=white) ![App Store: Not listed](https://img.shields.io/badge/App%20Store-Not%20listed-666666?style=for-the-badge&logo=appstore&logoColor=white)

No verified store listing is linked. Store badges indicate availability status, not download buttons.
<!-- platform-access:end -->

## Overview

ZellijMonitor is a local AI-agent observability playground. Inspect known tool calls, outcomes, p95 latency, token volume and estimated cost without connecting to a provider, submitting prompts or spending money.

This MVP models synthetic events, **not real agent telemetry**. It does not execute tools. Its default pricing inputs are illustrative and can be edited; they are not current provider prices or billing records.

## Features

- Original arcade operations-console UI: light, dark and system theme options in the Streamlit menu.
- A deterministic 48-event scenario across researcher, planner and reviewer roles.
- Filter by agent, tool and outcome — with consistent KPIs, charts and event history.
- Record mock metadata, reset sample data or clear the session.
- Configurable input/output token rates, estimated USD cost and nearest-rank p95 latency.
- Parameterized SQLite transactions with a bounded 1,000-event buffer.
- Metadata-only allowlist; raw prompts, responses, arguments and unrecognized payload keys are discarded.

## Screenshots

Actual browser captures of the same working app, with independent light and dark browser contexts.

| Desktop · Light | Desktop · Dark |
| --- | --- |
| ![Light mode desktop dashboard](assets/desktop-light.png) | ![Dark mode desktop dashboard](assets/desktop-dark.png) |

<p align="center">
  <img src="assets/mobile-light.png" width="260" alt="Mobile dashboard in light mode" />
  <img src="assets/mobile-dark.png" width="260" alt="Mobile dashboard in dark mode" />
</p>

## Quick start

Python 3.12 recommended.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell alternative: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the URL printed by Streamlit. The sample scenario loads automatically. The theme can be switched with **⋮ → Settings → Theme**, including System, Light and Dark. On a hosted app, use only synthetic metadata.

## Use cases

| Use case | Explore |
|---|---|
| Agent debugging | Which tools fail or are blocked? |
| Optimization | How does p95 latency vary between agents? |
| Cost visibility | How would different token pricing affect estimated spend? |
| Monitoring design | Which metadata is worth collecting without storing sensitive content? |

## Architecture

```mermaid
flowchart LR
    UI[Streamlit console] --> API[Monitor service]
    Demo[Deterministic simulator] --> API
    API --> V[Validated event schema]
    V --> R[(Session SQLite)]
    R --> F[Filters and aggregator]
    F --> UI
    P[User-defined pricing assumptions] --> F
```

A modular monolith separates UI, typed domain objects, repository and telemetry service. See [architecture](docs/ARCHITECTURE.md) and [threat model](docs/THREAT_MODEL.md).

## Repository layout

```text
ZellijMonitor/
├── app.py                       # dashboard and simulation form
├── src/
│   ├── models.py                # event and pricing contracts
│   ├── repository.py            # bounded SQLite storage
│   └── service.py               # ingestion, filtering and aggregation
├── assets/                      # original pixel branding
├── docs/                        # architecture and threat model
├── scripts/capture.py           # browser smoke test and screenshots
├── tests/                       # unit and Streamlit UI tests
├── .streamlit/config.toml       # light and dark themes
├── .github/workflows/           # lint, tests and browser artifact generation
├── requirements.txt
├── requirements-dev.txt
└── LICENSE
```

## Verification

```bash
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m pytest -q
python -m pip check
python -m playwright install chromium
python scripts/capture.py
```

The test suite checks the UI flow, input boundaries, dropped unrecognized keys, retention, filtering, cost and p95 calculations, as well as storage isolation. Local verification: **22 tests passed**, Ruff clean and pip dependency check successful on Python 3.12.16 with Streamlit 1.69.0.

The browser smoke-test passed locally using Chromium: four fresh contexts (desktop/mobile × light/dark) rendered the dashboard, captured actual screenshots and each recorded one mock event (48 → 49 calls). The images above are these captures. CI can repeat the workflow and produce new screenshot artifacts.

## Limits

This is an educational simulator, not a production observability system. There is no live SDK, real tool execution, authentication, multi-tenant access control or permanent telemetry storage. There is no LLM, API key or provider billing. Session data is lost when the browser session closes; no production or confidential event payload should be uploaded.

## License

MIT. See [LICENSE](LICENSE).

## Website and browser edition

**[Launch the interactive browser edition](https://abdelbarakh.github.io/ZellijMonitor/app/)** — no installation or account required. This is a separate, browser-native implementation of the project's core workflow. It does not run the Python backend; the original full application is unchanged. See the browser page for feature differences.

[Public project showcase](https://abdelbarakh.github.io/ZellijMonitor/) presents actual screenshots and installation instructions. GitHub Pages serves static content only; run the Python application locally as documented above.


## Preview releases

[Public pre-releases and source archives](https://github.com/Abdelbarakh/ZellijMonitor/releases) · [Release notes](docs/RELEASE_PREVIEW.md). The animated screenshot preview, when published, is attached to the pre-release; the browser application remains available from the live demo link above.

## Engineering & contribution

[![Engineering quality](https://github.com/Abdelbarakh/ZellijMonitor/actions/workflows/engineering-quality.yml/badge.svg)](https://github.com/Abdelbarakh/ZellijMonitor/actions/workflows/engineering-quality.yml)

[Architecture](docs/ARCHITECTURE.md) · [Engineering checks](docs/ENGINEERING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

The workflow badge reflects the aggregate result, including dependency auditing. See [current CI status and known advisory](docs/ENGINEERING.md#current-ci-status) for the exact failing job and verified passing checks. This remains a research preview.


## Portfolio review

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijmonitor/) · [QA snapshot and limitations](docs/CASE_STUDY.md#portfolio-qa-snapshot--29-december-2026) · [Current CI and deployments](https://github.com/Abdelbarakh/ZellijMonitor/actions)
