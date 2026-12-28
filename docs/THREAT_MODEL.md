# Threat model

| Risk | Mitigation in MVP | Remaining limit |
|---|---|---|
| Unknown/shell tool | Strict known tool names; no tool execution | No live authorization integration |
| Sensitive prompt or response stored | Accept only fixed enum and bounded numeric metadata; drop all unknown keys | Do not connect real agents; no generic DLP engine |
| SQL injection | Parameterized SQL plus input validation | No externally exposed ingest endpoint |
| Resource exhaustion via history | 1,000-event bounded store; numeric caps | No host-level quotas or DDoS controls |
| Data crossing sessions | In-memory repository per Streamlit session | Not authenticated production isolation |
| Misleading billing | Editable rates, estimated USD labels; synthetic event banner | No current price source/provider reconciliation |
| Stale telemetry | Reset and clear explicitly; no persistence | No durable audit retention |

The application treats supplied metadata as data only, not executable instructions. It stores no raw prompts, responses, tool arguments, user identities, credentials, or real provider events. Use synthetic data only in a public deployment. No real secrets are needed.
