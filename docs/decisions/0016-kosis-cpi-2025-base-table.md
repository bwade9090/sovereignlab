# ADR 0016: capture the KOSIS CPI from its 2025=100 table

- Status: accepted — owner-approved on 2026-12-21
- Date: 2026-12-21
- Related: ADR 0004; ADR 0007; ADR 0010; ADR 0013; charter v2.6 §4 and §12;
  `data/rights/kor-rtd-rights-2026-12-21.json`
- Amends: ADR 0007 decision 1 gains a successor scope; its 2020=100 scope and every capture made
  under it stand. The bundle's superseded-catalog rule (ADR 0004) gains decision 3 below.

## Context

On 2026-12-18 국가데이터처 rebased the consumer price index from 2020=100 to 2025=100. The same
day KOSIS deleted the 14 existing tables of the 소비자물가조사 and published 14 new ones (KOSIS
notice "소비자물가조사 통계표 변경 안내", boardIdx 2580). One of the deleted tables was
`DT_1J22003`, 「소비자물가지수(2020＝100)」, the only KOSIS scope the owner approved (ADR 0007).
The 2026-12-15 capture was its last: 743 monthly rows, January 1965 to November 2026.

The scheduled capture of 2026-12-21 failed on both attempts. KOSIS answered the request for
`DT_1J22003` with HTTP 200 and `{"err":"21","errMsg":"해당 통계표가 존재하지 않습니다."}`, which
the harvester rejected as an invalid response. The harvester writes nothing unless every
provider succeeds, so that week's OECD and ECOS captures were lost with it, and every later run
would have failed the same way.

The successor is `DT_1M25003`, 「소비자물가지수(2025＝100)」. Read-only calls with the owner's key
on 2026-12-21 found that the KOSIS statistics list places it under 국내통계 주제별, survey
`1964001`. It has one item, `T`, named 「소비자물가지수(2025＝100)」, and the 도시별
classification includes `T10`, 전국. The national series has 743 monthly rows from January 1965
to November 2026, back-cast to the new base: 2026-11 is 103.36, and 2025 averages 100.0. Unlike
the old table, its rows carry no `UNIT_NM` field. The KOSIS use guide, re-read the same day,
grants the same terms for domestic statistics as on 2026-07-17.

## Decision

1. **Approve the exact scope `101/DT_1M25003/T/T10` as `allowed`.** The ruling is the 2020=100
   ruling moved to its successor table: the same publisher and producer, the same survey, the
   same domestic content category, and the same operations and attribution. It is recorded in
   the append-only catalog `kor-rtd-rights-2026-12-21`, which supersedes `kor-rtd-rights-2026-07-17`
   and carries its four decisions forward unchanged. The use guide as read on 2026-12-21 is
   recorded as instrument `kosis-use-guide-2026-12-21`.
2. **The weekly harvester requests `DT_1M25003` instead of `DT_1J22003`.** It checks the exact
   table and item names, which carry the base year, and no longer expects `UNIT_NM`. When KOSIS
   answers with an error object, the harvester reports its code and message.
3. **A capture keeps the catalog it was made under.** A source may link to a superseded catalog
   if it was retrieved before the superseding catalog was recorded and the active catalog still
   carries the same ruling unchanged. A changed or withdrawn ruling still invalidates the link,
   and a capture made after the new catalog must link to it. Without this rule a new ruling would
   invalidate every earlier capture, and append-only captures could never be repaired.
4. **The two bases are not chained.** The 2020=100 series ends with the 2026-12-15 capture. The
   2025=100 captures start with the 2026-12-21 one and stay archive-only (ADR 0010). The two
   series have different values for every month, so no answer may compare them across the
   switch. Admitting the 2025=100 captures needs a new evidence version, a snapshot binding, a
   normalization rule for 2025=100, and a wider `read_snapshot_as_of` contract. The last of these
   changes a public JSON Schema, so each step is a separate owner decision.
5. **Recover the week by hand.** The owner authorized a manual dispatch of the weekly capture
   once the fix is on `main`. It records its real capture time.

## Approval record

Hyungbae Cho chose, in the active task on 2026-12-21, to switch the KOSIS capture directly to the
2025=100 table and to dispatch the weekly capture by hand once the fix was in place. The exact
identifiers above come from the read-only verification that followed, using the owner's KOSIS
key. The approval, recorded at 2026-12-21T12:07:27Z, covers only the exact scope
`101/DT_1M25003/T/T10`; no neighboring KOSIS table, item, geography, or content category is
implied.

## Alternatives considered

- **Pause the KOSIS capture until a later decision.** It would have restored the OECD and ECOS
  captures with no new ruling. The owner chose to switch at once.
- **Let each provider fail on its own.** A broken provider would no longer block the others, but
  every evidence registry assumes that each capture holds every series. Not chosen now.
- **Add a separate catalog that holds only the new ruling.** It avoids superseding the 2026-07-17
  catalog, but the harvester links every manifest to one catalog, and the architecture records
  each new ruling as a catalog that supersedes the previous one. Rejected.
- **Back-fill 2025=100 values into earlier weeks.** Rejected: captures are append-only, and the
  table did not exist before 2026-12-18.

## Consequences

- The weekly capture holds the KOSIS CPI again, now on the 2025=100 base, with the OECD and ECOS
  series. The scheduled run of 2026-12-21 stays a failure in the record; the week's capture is
  the manual dispatch.
- Evidence versions 1 to 3, the approved records, and the committed traces are unchanged. They
  read the 2020=100 captures through registries that pin the 2026-07-16 and 2026-07-17 catalogs.
- `kv-core-data-04` and the unauthored `kv-core-both-04` cite the 2026-07-17 KOSIS snapshot, so
  they are unaffected.
- Until the first 2025=100 capture is committed, the offline capture fixture replays a one-row
  response in the new table's exact shape.

## Revisit triggers

- KOSIS renames, changes, or deletes `DT_1M25003`.
- The owner admits 2025=100 captures into an evidence version.
- 국가데이터처 rebases the CPI again.
