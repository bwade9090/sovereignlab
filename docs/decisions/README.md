# Architecture decision records

Use ADRs for decisions that materially affect reproducibility, evaluation validity, cost, security, public data rights, or system architecture.

File naming: `NNNN-short-kebab-case-title.md`.

Each ADR should contain:

- Status and date.
- Context and constraints.
- Decision.
- Alternatives considered.
- Consequences and an explicit revisit trigger.

Accepted records are not silently rewritten. Supersede them with a new ADR and cross-link both records.

## Index

- [0001 — Project foundation and compute boundary](0001-project-foundation.md)
- [0002 — Evidence schema contract](0002-evidence-schema-contract.md)
- [0003 — K-VINTAGE on KOR-RTD reorientation and vintage-aware tool semantics](0003-kvintage-reorientation.md)
  — **accepted; decision 6's KOGL-only wording partially superseded by ADR 0004**
- [0004 — Source-specific redistribution evidence](0004-source-specific-redistribution-evidence.md)
  — **accepted 2026-07-16**
- [0005 — Edition availability and vintage contract](0005-edition-availability-and-vintage-contract.md)
  — **accepted 2026-07-16**
- [0006 — Employer-risk review for personal-capacity public activity](0006-employer-risk-review.md)
  — **accepted 2026-07-17 (owner-authored answers)**
- [0007 — Expand approved capture scopes to KOSIS CPI and OECD Korea CLI](0007-kosis-cpi-oecd-cli-rights.md)
  — **accepted 2026-07-17 (owner-approved exact scopes)**
- [0008 — Typed function-calling execution contract and deferred bounded tool loop](0008-function-calling-execution-contract.md)
  — **accepted 2026-07-28 (owner-approved; charter v2.4)**
- [0009 — Bank of Korea Economic Outlook public-data rights](0009-bok-economic-outlook-public-data-rights.md)
  — **accepted 2026-07-28 (owner-approved publication-family classification; charter v2.5)**
- [0010 — Keep weekly captures archive-only until a trusted registry admits them](0010-weekly-capture-archive-admission.md)
  — **accepted 2026-11-02 (owner-approved weekly harvester repair)**
- [0011 — Date document manifests no earlier than their exact attachment bytes](0011-document-publication-dates-follow-exact-bytes.md)
  — **accepted 2026-11-02 (owner-approved option A; `kv-core-doc-01` re-reviewed)**
- [0012 — Right-size the engineering process, documents, code, and tests](0012-right-size-engineering-process.md)
  — **accepted 2026-11-13 (owner-requested; amends ADR 0010 decisions 3, 4, and 6)**
- [0013 — Admit captures through 2026-11-23 as evidence version 2](0013-admit-captures-through-2026-11-23.md)
  — **accepted 2026-11-24 (owner-approved second CLI capture and registry admission)**
- [0014 — Tier-2 probe set v1 and the edition split](0014-tier-2-probe-set-and-edition-split.md)
  — **accepted 2026-11-24 (owner-requested generator; owner chose test = `202610`); audit target
  and newer-edition trigger amended by ADR 0015**
- [0015 — Probe set v2 on evidence version 3, and a probe freeze](0015-probe-set-v2-and-probe-freeze.md)
  — **accepted 2026-12-17 (owner-approved; amends ADR 0014 decision 6 and a revisit trigger);
  audit pending**
- [0016 — Capture the KOSIS CPI from its 2025=100 table](0016-kosis-cpi-2025-base-table.md)
  — **accepted 2026-12-21 (owner-approved successor scope `101/DT_1M25003/T/T10`; adds a successor
  to ADR 0007 decision 1)**
