# CIVITAS IV — Specification registry

2026-11-30: PHASE 1–4 approved by user; PHASE 5 initiated.

Status: PHASE 5-00C. The [manifest](approved_sources/manifest.json) identifies the recovered transcript. The fixed-commit audit verified 154 transcript hashes, 42 DS/SM/IM approval copies and six supplemental copies. Historical coverage, semantic consistency and permanent requirement-to-test traceability are still under review. The table tracks consolidated specification deliverables.

| Document | Scope | Registration |
|---|---|---|
| MASTER_SPECIFICATION.md | SPEC 01–20 including supplements | Pending source recovery |
| INTEGRATION_RULES.md | Integration principles and IR01–09 | Pending source recovery |
| DATA_SCHEMA.md | MD01–18 and DS01–14 | Pending source recovery |
| SIMULATION_MODEL.md | SM01–18 | Pending source recovery |
| IMPLEMENTATION_DESIGN.md | IM01–10 | Pending source recovery |
| PARAMETERS.json | Approved and provisional parameters | Pending verification |
| VALIDATION.md | Tests and evidence | Not executed |

## Development rules
- main remains the existing public version; develop is the CIVITAS IV integration branch.
- No approved requirement may be silently removed or replaced by a summary.
- Track permanent requirement IDs, source text, dependencies, implementation and test evidence.
- Distinguish approval, design, implementation, unit test, integration test and long-term validation.
- Preserve deterministic history, resource accounting, permanent archives and six original civilization lineages.
- No claims of passing tests without execution evidence.

## Next gate
Recover full approved source texts, resolve conflicts explicitly, register and verify documents before foundation implementation. No engine changes in this commit.
