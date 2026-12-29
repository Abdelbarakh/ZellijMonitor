# Security policy

ZellijMonitor is a research prototype for simulated agent telemetry, not a production observability service. Use synthetic metadata; never import raw prompts, credentials, personal information or confidential provider logs. The workbench does not run Google Analytics; its public information page uses opt-in website analytics. See [threat model](docs/THREAT_MODEL.md).

Report vulnerabilities through private vulnerability reporting if available in the repository Security tab. Otherwise ask the maintainer to establish a private channel without including sensitive details in public issues.

## Known dependency advisory

See [current CI status and upstream Pillow advisory](docs/ENGINEERING.md#current-ci-status) for the current review, evidence, and remediation plan. The dependency remains flagged while awaiting an upstream patched release.
