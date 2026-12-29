# SovereignLab project status

This page states the present and is edited in place. Git history is the log of how it got here.

## Current state

- **Milestone:** M2 — benchmark and baselines (charter v2.5 §7). The M1b week-1 gate passed on
  2026-07-18.
- **Approved core:** 26 of 40 records (13 of 20 Korean/English pairs). No draft is pending.
- **Tier-2 probes:** 266 as-of value records and 12 future-period records in probe set v2,
  counted apart from the core. The owner's audit of the sample is pending.
- **Next step:** the owner audits the probe sample listed in `data/benchmark/probes/README.md`.
  The next core pair or slice is not selected; the owner chooses it, and nothing is drafted or
  approved before that.
- **Latest change:** on 2026-12-18 KOSIS deleted the approved 2020=100 CPI table `DT_1J22003`
  when the CPI was rebased, which broke the weekly capture. On 2026-12-21 the owner approved its
  2025=100 successor `DT_1M25003` (ADR 0016), and the harvester now captures it. That week's
  capture, the first on the new base, was taken from a Claude Code session (`36a9ecc`) after the
  manual dispatch timed out connecting to KOSIS.

## Benchmark core

Each pair is one Korean and one English record. Approved records live in
`data/benchmark/core/`; the allocation is `data/benchmark/core-authoring-matrix-v1.json`, which
the owner approved on 2026-07-25.

| Pair | Route | Split | Status | Batch file | Approved |
| --- | --- | --- | --- | --- | --- |
| `kv-core-doc-01` | documents | train | approved | `core-batch-002.jsonl` | 2026-07-29; re-approved 2026-11-02 (ADR 0011) |
| `kv-core-doc-02` | documents | train | approved | `core-batch-011.jsonl` | 2026-11-02 |
| `kv-core-doc-03` | documents | train | unauthored | — | — |
| `kv-core-doc-04` | documents | dev | unauthored | — | — |
| `kv-core-doc-05` | documents | test | unauthored | — | — |
| `kv-core-data-01` | data | train | approved | `core-batch-001.jsonl` | 2026-07-25 |
| `kv-core-data-02` | data | train | approved | `core-batch-003.jsonl` | 2026-08-20 |
| `kv-core-data-03` | data | train | approved | `core-batch-004.jsonl` | 2026-08-21 |
| `kv-core-data-04` | data | dev | approved | `core-batch-005.jsonl` | 2026-08-25 |
| `kv-core-data-05` | data | test | reserved | — | — |
| `kv-core-both-01` | documents and data | train | approved | `core-batch-010.jsonl` | 2026-11-02 |
| `kv-core-both-02` | documents and data | train | approved | `core-batch-012.jsonl` | 2026-11-02 |
| `kv-core-both-03` | documents and data | train | unauthored | — | — |
| `kv-core-both-04` | documents and data | dev | unauthored | — | — |
| `kv-core-both-05` | documents and data | test | reserved | — | — |
| `kv-core-abstain-01` | abstain | train | approved | `core-batch-001.jsonl` | 2026-07-25 |
| `kv-core-abstain-02` | abstain | train | approved | `core-batch-006.jsonl` | 2026-08-26 |
| `kv-core-abstain-03` | abstain | train | approved | `core-batch-007.jsonl` | 2026-08-26 |
| `kv-core-abstain-04` | abstain | dev | approved | `core-batch-008.jsonl` | 2026-08-27 |
| `kv-core-abstain-05` | abstain | test | approved | `core-batch-009.jsonl` | 2026-08-27 |

What the remaining slots need before they can be authored:

- `kv-core-doc-03` and `kv-core-both-03` need the May 2025 Bank of Korea outlook;
  `kv-core-doc-04` and `kv-core-both-04` need the November 2024 outlook; `kv-core-doc-05` and
  `kv-core-both-05` need the May 2024 outlook. Each release first needs its official Korean and
  English manifests under ADR 0009, dated under ADR 0011, as its own reviewable unit.
- `kv-core-data-05` and `kv-core-both-05` use OECD edition `202610`, admitted since evidence v2,
  as their test-split data release, by the owner's choice on 2026-11-24 (ADR 0014). Its manifest and
  availability evidence are committed, so `kv-core-data-05` can be drafted once the owner selects
  it. The matrix's placeholder unit `reserved-future-data-release-test-01` and its intent are
  replaced in the owner's review of those pairs.

## Tier-2 probes

Probe set v2, `data/benchmark/probes/kv-probes-oecd-cli-v2.jsonl` (ADR 0015), is machine-generated
from evidence v3. It is never counted with the core. Probe set v1 (ADR 0014), generated from
evidence v2, stays committed and frozen but is superseded.

| Edition | Split | As-of value | Revision traps among them | Future period |
| --- | --- | ---: | ---: | ---: |
| `202607` | train | 84 | 84 | 4 |
| `202610` | test | 90 | 78 | 4 |
| `202611` | dev | 92 | 68 | 4 |

Counts are records, half Korean and half English; `python scripts/generate_probes.py --check`
prints them. The 266 as-of value records are the charter's tier-2 data-route items. The 12
future-period records are abstentions and are reported as a family of their own.

- **Audit:** pending. The charter requires a documented human audit of a sample; the probe README
  lists the 20 sampled pairs and the checks. ADR 0015 moved the audit from v1 to v2, and the sample
  names the same pairs.
- **Edition `202612`** has no split. It only marks revision traps in the older editions, so no core
  record or probe may use it.
- **Frozen:** no new probe set is generated before baseline results on v2 are recorded, even when
  a newer evidence version is admitted.

## What exists

- **Evidence contracts** — 13 JSON Schemas in `data/schemas/`, generated from
  `src/sovereignlab/schemas/`.
- **Rights catalogs** — `data/rights/` (2026-07-16, 2026-07-17, and 2026-12-21). The approved
  series are ECOS GDP, ECOS current account, KOSIS national CPI, and the OECD Korea
  amplitude-adjusted CLI. The KOSIS CPI has two `allowed` scopes, the deleted 2020=100 table and
  its 2025=100 successor.
- **Weekly harvester** — `sovereignlab.harvest.weekly`, run by GitHub Actions; append-only.
- **Availability ledger and fail-closed resolver** — `sovereignlab.vintage`, tool
  `resolve_stes_as_of`. Evidence v1 uses the 2026-07-17 Korea CLI archive (239 editions, through
  `202607`), v2 the 2026-11-24 archive (242 editions, through `202611`), and v3 the 2026-12-15
  archive (243 editions, through `202612`).
- **Snapshot reader** — `sovereignlab.snapshots`, tool `read_snapshot_as_of`, over the 2026-07-17
  ECOS/KOSIS captures (v1), every weekly capture through 2026-11-23 (v2), or every weekly capture
  through 2026-12-15 (v3).
- **Evidence versions** — v1, v2, and v3 coexist (ADR 0013). Vintage records are checked against
  the version whose ledger they name; other records and new work use v3.
- **Temporal retrieval** — `sovereignlab.retrieval`, tool `retrieve_temporal_documents`, over a
  synthetic bilingual corpus. Real report text is not committed or searchable.
- **Document manifests** — the Bank of Korea May 2026 and November 2025 outlooks, Korean and
  English. The PDFs stay in the Git-ignored `data/raw/`.
- **Execution path** — `sovereignlab.execution`: typed function calling with five committed
  traces in `traces/replay/v1/`.
- **Number normalization** — `sovereignlab.normalization`, specified in
  `docs/project/06_number_normalization_spec.md`.
- **QLoRA compatibility spike** — `experiments/qlora/`: a one-step Ministral 3 3B run passed on
  2026-07-18. It shows the training path loads, updates, and saves an adapter; it is not a
  model-quality result, and it does not need to be repeated.

Not built: any provider or live-model integration, the evaluation scorer, the four-variant
baseline suite, and the bounded tool loop (deferred to v1.1 by ADR 0008).

## Weekly capture

- **Schedule:** `.github/workflows/weekly-harvest.yml`, Mondays 02:17 UTC, plus manual dispatch.
  Since November GitHub has started scheduled runs 7 to 15 hours late, so a run can land in the
  Korean night; manifests record the real capture time.
- **Gate:** a capture is committed when `tests/test_committed_data.py` and the harvester tests
  pass on the runner. The commit is rebased onto `main` before it is pushed, so pushing to `main`
  during a run is safe.
- **Captures:** weekly since 2026-11-02 (`fe4f9a9`, an owner-authorized manual dispatch); the
  first scheduled run to succeed was 2026-11-09 (`807e713`). The scheduled run of 2026-12-14
  started at 02:20 KST on 12-15 and could not connect to KOSIS for three minutes, so it committed
  nothing. That week's capture was taken on 2026-12-15 by an owner-authorized manual dispatch
  (`26ba5ae`), with its real timestamp. The scheduled run of 2026-12-21 failed because KOSIS had
  deleted the CPI table, and the owner-authorized dispatch after the fix (run #26) timed out
  connecting to KOSIS on both attempts. With the owner's authorization, that week's capture was
  taken from a Claude Code session at 2026-12-21T12:49Z, after the same gate (`36a9ecc`). The
  scheduled run of 2026-12-28 (#27) committed OECD and KOSIS without ECOS, which timed out on both
  attempts (`ab7c4f8`); a session capture on 2026-12-29T14:20Z holds all five series (`b26acce`).
  Git history lists every capture.
- **KOSIS CPI:** captures through 2026-12-15 hold the 2020=100 table `DT_1J22003`, ending at
  November 2026; captures from 2026-12-21 hold the 2025=100 table `DT_1M25003` (ADR 0016). The two
  bases are never chained. Admitting the 2025=100 captures needs a new evidence version, a
  snapshot binding, a 2025=100 normalization rule, and a wider `read_snapshot_as_of` contract.
- **ECOS and KOSIS from GitHub runners:** connections timed out in run #23 (KOSIS), #26 (KOSIS),
  and #27 (ECOS), while a session reached both providers the same day or the next. In #26 and #27
  a retry on the same runner timed out again, so since 2026-12-29 each attempt gets a new runner.
  An owner-authorized test dispatch that day (#28, `3f7d92e`) captured all five series on its first
  attempt, so the later attempts have not run yet and whether a new runner is enough is not known.
- **OECD edition rollovers:** edition `202611` was absent at 2026-11-09T09:45Z and available by
  2026-11-10T12:57Z; the 2026-11-16 capture first saw it. Charter §7 calls this first rollover the
  primary live event; its 48-hour cited-note target was missed because nothing watched for it.
  Edition `202612` was absent at 2026-12-07T11:29Z and available by 2026-12-08T12:58Z; the
  2026-12-15 capture first saw it.
- **Revisions:** no ECOS or KOSIS capture held a revised value until 2026-12-15, when seasonally
  adjusted real GDP for 2026Q3 read 606,848.3 billion won against 606,288.1 in the 2026-12-07
  capture. Every other change between captures has been a newly added month.
- **Permanent gap:** none of the 16 scheduled runs from 2026-07-20 through 2026-11-02 committed a
  capture. Never backfill it, and disclose it wherever capture coverage is described.
- **Archive-only:** captures newer than the 2026-12-15 ones are not used by the tools or the
  benchmark until the owner admits them in a later evidence version (ADRs 0010 and 0013).
- **If a scheduled run fails:** three attempts were made, so a failure email means that nothing was
  committed, that the capture was committed without an ECOS or KOSIS series, or that a capture did
  not pass its checks. A run that a later attempt rescues succeeds and sends no email. Recover the
  week before the following Monday under the standing rule in AGENTS.md: diagnose, fix, capture once
  more through the same gate, and report here. Only a fix that needs a rights decision or a wider
  scope waits for the owner.

## Blockers and environment notes

- **GPU:** no development machine has a training GPU. The RunPod A40/CUDA 13 path is verified and
  no Pod is active. Any new paid Pod or training run needs owner authorization and an estimate.
- **Machine-local, never in Git:** `.venv`, `.env`, the GitHub CLI login (Mac only), the RunPod
  CLI and its SSH key (Mac only), and the outlook PDFs under `data/raw/` (check their size and
  SHA-256 against the manifests before use).
- **Actions secrets:** `ECOS_API_KEY` and `KOSIS_API_KEY` are configured. Their plaintext cannot
  be read back, so a local `.env` needs its own keys.
- **Windows:** the user-level Python launcher has been unreliable; find a working Python 3.12 with
  `where.exe python` and never commit its path. A stale repository-root `.pytest_tmp` directory
  can keep an access-denying ACL that fails every pytest run with `WinError 5`; leave it alone and
  pass `--basetemp` pointing at a fresh OS temporary directory. `requirements.txt` pins `tzdata`
  for `win32` only, because a standard Windows Python has no IANA timezone database; keep it.
  Give large parametrized tests short explicit IDs, or Windows hits its environment-variable limit.
- **Vintage coverage:** OECD edition codes do not encode release dates, so an edition can be
  dated only if a capture saw it appear. Under v3 the resolver answers from 2026-07-08 to
  2026-07-16 (`202607`), 2026-10-08 to 2026-11-08 (`202610`), 2026-11-10 to 2026-12-06
  (`202611`), and 2026-12-08 to 2026-12-14 (`202612`). It abstains from 2026-07-17 to 2026-10-07,
  the lasting cost of the capture gap, and on 2026-11-09 and 2026-12-07, each of which falls
  between the last capture without the next edition and the first proof that it was out. The 329
  editions before `202607` remain undated.

## Spend ledger

Approved ceiling: USD 100. Only paid operations are listed; all other work to date used free
public APIs or ran offline.

| Date | Operation | Cost |
| --- | --- | ---: |
| 2026-07-18 | RunPod A40/CUDA 13 Ministral 3 QLoRA compatibility run: 1,832,105 ms across five provisioning/success Pods, all deleted | $0.23584524099715054 |

**Cumulative external spend: $0.23584524099715054 of $100.00.**

## Verified facts

The 2026-07-15 verification record (request URLs, byte and edition counts, the EO114–EO119 claim
boundary, and the use-guide findings) is in
[`docs/discovery/03_week1_verification_log.md`](discovery/03_week1_verification_log.md). Two facts
that the log does not carry:

- `DF_MEI_ARCHIVE` uses `OECD:DSD_MEI_ARCHIVE(1.0)` with `isFinal=true`, and the STES dimension
  order is `REF_AREA.FREQ.MEASURE.UNIT_MEASURE.ACTIVITY.EDITION`.
- OECD content published before 2024-07-01 falls under the OECD Terms and Conditions rather than
  the later default CC BY 4.0. `DF_MEI_ARCHIVE` exposed no licence or rights field and stays
  metadata-only.

## Owner decisions closed

Approvals of individual benchmark pairs are in the table above. The other closed decisions:

- 2026-07-16 — ADR 0005 approved in full: the edition-availability ledger, the fail-closed
  resolver, and the Asia/Seoul end-of-day cutoff. ADR 0004's source-specific rights policy and the
  first two ECOS rulings were approved the same day.
- 2026-07-16 — OECD observations stay metadata-only pending dataset-specific and third-party
  rights confirmation. ADR 0007 later lifted this only for the exact CLI series
  `KOR.M.LI_AA.IX._T`.
- 2026-07-17 — the employer-risk review required by charter §7, recorded verbatim in ADR 0006.
- 2026-07-17 — KOSIS national CPI and the OECD Korea CLI approved as exact scopes (ADR 0007).
- 2026-07-28 — the typed function-calling execution contract (ADR 0008) and the Bank of Korea
  Economic Outlook public-data ruling (ADR 0009).
- 2026-11-02 — weekly captures are archive-only until admitted (ADR 0010), and document manifests
  are dated from their exact bytes (ADR 0011).
- 2026-11-13 — the engineering process, documents, code, and tests were reduced (ADR 0012).
- 2026-11-24 — a second manual Korea CLI capture and evidence version 2, admitting every capture
  through 2026-11-23 (ADR 0013).
- 2026-11-24 — the tier-2 probe generator, with probes split by OECD edition: `202607` train,
  `202610` test, and `202611` dev. Choosing `202610` for test also made it the core's reserved
  test-split data release (ADR 0014).
- 2026-12-15 — a manual dispatch of the weekly capture after the failed 2026-12-14 run, and a
  third manual Korea CLI capture, through edition `202612`, which ADR 0013 requires the owner to
  approve.
- 2026-12-15 — evidence version 3, admitting every capture through 2026-12-15, including that
  archive, under the rules of ADR 0013.
- 2026-12-17 — probe set v2 from evidence v3, with edition `202612` used only to mark revision
  traps, the audit moved to v2, and v2 frozen until baseline results are recorded (ADR 0015).
- 2026-12-21 — the 2025=100 KOSIS CPI scope `101/DT_1M25003/T/T10` approved as `allowed`, with the
  superseding rights catalog `kor-rtd-rights-2026-12-21` and charter v2.6 (ADR 0016); a manual
  dispatch of the weekly capture; and, after that dispatch timed out on KOSIS, taking the week's
  capture from a Claude Code session.
- 2026-12-21 — fewer routine owner decisions (AGENTS.md). A failed weekly capture may be recovered
  without asking; evidence admissions, with any fresh Korea CLI archive capture, are proposed only
  when a record or probe set needs newer evidence; and choices outside the owner list are the
  contributor's call, reported after the fact.
