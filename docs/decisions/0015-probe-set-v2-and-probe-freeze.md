# ADR 0015: probe set v2 on evidence version 3, and a probe freeze

- Status: accepted — owner-approved on 2026-12-17
- Date: 2026-12-17
- Related: charter §5; ADR 0013; ADR 0014; `data/benchmark/probes/README.md`
- Amends: ADR 0014's audit target (decision 6) and its revisit trigger on newer editions. Its
  other decisions stand.

## Context

Evidence version 3, admitted on 2026-12-15, adds Korea CLI edition `202612`. It revises 34 of the
46 months from January 2023 to October 2026 relative to `202611`. That meets a revisit trigger of
ADR 0014: an edition newer than `202611` is admitted.

Probe set v1 is pinned to evidence version 2. Its dev split, edition `202611`, has no revision
traps, because nothing newer than `202611` was admitted when it was generated. Tuning or
selecting a model on dev therefore could not see temporal leakage, the headline metric. No model
has been tuned or selected on the probes, and the owner has not yet audited the v1 sample.

Generated from evidence version 3 with every answerable edition asked, the set would hold 360
as-of value records, more than the charter's tier-2 range of 200–300. The 94 records for `202612`
would all be `unrevised`, because no admitted edition is newer. They could not detect leakage:
an answer copied from the newest edition would pass every one of them.

## Decision

1. **Probe set `kv-probes-oecd-cli-v2`.** `sovereignlab.probes` generates it from evidence
   version 3 with ADR 0014's design: the same two families, cutoffs from the ledger, golds from
   the resolver, drafts only, and the same split rule in both tiers.
2. **The split is unchanged, and `202612` is a reference edition.** `202607` stays train, `202610`
   test, and `202611` dev. Edition `202612` gets no questions and no split. It only marks revision
   traps: a record is a trap when any later edition in the admitted archive holds a different
   value, and `202612` is one of those editions. Having no split, it may not be used by any core
   record or probe; `tests/benchmark/test_core.py` already enforces this for the core.
3. **Probe set v1 is frozen beside v2.** Its file stays unchanged and must still regenerate byte
   for byte from evidence version 2. `scripts/generate_probes.py --write` rewrites only the current
   set. v2 supersedes v1 for every use.
4. **The audit moves to v2.** The sampling rule of ADR 0014 decision 6 is unchanged. Both sets have
   the same record IDs in the same order, so the sample names the same 20 pairs.
5. **v2 is frozen for evaluation.** No new probe set is generated before baseline results on v2 are
   recorded, even when a newer evidence version is admitted. OECD publishes an edition every
   month, so regenerating on each one would never leave a fixed evaluation set. This replaces
   ADR 0014's revisit trigger on newer editions.

## Alternatives considered

- **Keep v1.** Rejected: its dev split cannot measure leakage, and the cheapest time to change the
  set is before the audit and before any model uses it.
- **Put `202612` in test.** The next best option: it follows the convention that the newest data
  is the test set, and test would span two editions. Rejected because its records add no revision
  traps, the reason the owner declined `202611` for test in ADR 0014, and because the set would
  exceed the charter's range.
- **Put `202612` in dev.** Rejected: dev would grow by 98 records, none of which can detect
  leakage, and the set would exceed the charter's range.
- **Put `202612` in train.** Rejected: training on the newest values teaches the later vintage
  that the dev and test traps exist to catch. September 2026, for example, is 101.9 in `202612`
  and 102.22 in the dev edition `202611`. Values that change belong in tools, not in fine-tuning.
- **Ask fewer months per edition to stay in range.** Rejected: it would change every edition's
  questions in order to add an edition that cannot detect leakage.

## Consequences

- 278 records, 139 pairs, 139 records in each language. Train has 84 as-of value records (all
  revision traps), test 90 (78 traps), and dev 92 (68 traps); each split also has 4
  future-period records. Revision traps rise from 124 to 230 of the 266 as-of value records.
- Against v1, the record IDs and their order are the same, and every gold value is unchanged.
  106 records become revision traps, 38 in test and 68 in dev. Edition `202611` is now answerable
  from 2026-11-10 to 2026-12-06 rather than to 2026-11-22, so 70 of its records have a new cutoff.
  Every as-of record cites the 2026-12-15 archive and ledger.
- One train trap, August 2023 in `202607`, was revised in `202610` and revised back in `202612`.
  An answer from the newest edition passes it.
- The cutoffs from 2026-12-08 to 2026-12-14, on which the ledger selects `202612`, are never asked.
- ECOS and KOSIS probes stay deferred (ADR 0014). The first revised ECOS value, 2026Q3 GDP in the
  2026-12-15 capture, would make a single trap pair.

## Revisit triggers

- The owner records the audit, or the audit finds an error.
- Baseline results on v2 are recorded.
- `kv-core-data-05` or `kv-core-both-05` is drafted.
- Any model is tuned or selected on probe data.
