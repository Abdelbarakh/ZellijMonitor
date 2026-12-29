# Engineering checks

[Engineering quality workflow](../.github/workflows/engineering-quality.yml) runs on pushes to main, pull requests, manual dispatch and a weekly schedule. Existing CI continues to verify the app. Coverage reports are generated as artifacts and describe exercised source, not completeness. Coverage is scoped to src, not complete browser or UI behavior.

Dependency scans use pip-audit; a finding or scan failure is visible as a failed job. A successful scan is not proof of security. Dependabot is configured for weekly dependency proposals; maintenance of those PRs is manual. No automated fixes or merges are enabled.

A reproducible performance benchmark is a roadmap task; no new performance scores are claimed.

[Architecture](ARCHITECTURE.md) · [Security](../SECURITY.md) · [Roadmap](../ROADMAP.md)

## Current CI status

**Project status (verified 29 Dec 2026):** The application remains functional in its documented research-preview scope. [Application tests passed](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52431929335) and the source coverage job passed. [Browser verification passed](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52431929419). [Open the working browser demo](https://abdelbarakh.github.io/ZellijMonitor/app/). The static demo is a separate browser-native implementation; it does not run the Python backend.

**Why Engineering quality is failing:** the `python-dependency-audit` job in the [verified CI run](https://github.com/Abdelbarakh/ZellijMonitor/actions/runs/52431929345) reports one known advisory in Pillow 13.0.0, installed transitively by Streamlit: [CVE-2026-137940 / GHSA-rr9w-vmjp-9cg9](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9). The advisory concerns a potential application crash in Pillow's ImageMath integer arithmetic. Our review found no direct use of ImageMath in ZellijMonitor's application source. This does not establish that the dependency is safe or that every indirect path is unreachable. The upstream advisory lists no patched release as of this review. The dependency audit remains visibly failing; no alert is ignored. Dependabot and weekly scans remain enabled. When a patched version is published, update the dependency and rerun tests and the audit.
