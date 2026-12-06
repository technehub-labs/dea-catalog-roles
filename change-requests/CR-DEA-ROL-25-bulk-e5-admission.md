# CR-DEA-ROL-25: Bulk E5 Canonical Admission (1,242 Roles)

| Field | Value |
|---|---|
| CR id | CR-DEA-ROL-25 |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-06 |
| Scope | dea-catalog-roles (entities/v1-alpha, CATALOG.yaml, scripts/, docs/distinctness-register.md) |
| Metamodel | dea-metamodel v0.3.0 (`dea:entity-role`) |
| Related | EVIDENCE.md (ratings E0–E5), GOVERNANCE.md §4, CR-DEA-ROL-05 (bulk pipeline), CR-DEA-ROL-24 (shard layout), CR-DEA-SKL-03 (skills canonical admission — cross-catalog corroboration) |

## Objective

Admit the remaining 1,242 proposed role records to the canonical state
(E5, active v0.2.0), completing the catalog: 1,252/1,252 records
canonical, no standing proposed population.

## Trigger

Portfolio directive (2026-12-05/06): every `dea-catalog-*` repository is to
hold canonical entities. The 10 curated roles reached E5 through individual
tranche CRs; the 1,242 batch and specialist roles awaited bulk review.

## Admission transform

Per record (mechanics: `scripts/promote_roles.py`):

- `lifecycle_status`: `proposed` → `active`; `version`: `0.1.0` → `0.2.0`.
- `metadata.evidence_rating`: `E5`; `metadata.evidence_ladder` appended
  with five dated stages. The ladder cites **only evidence that exists**:
  - **Batch roles** (with domain/function metadata): E1 = the bulk batch
    row (CR-ROL-RICH-000); E2 = the family-recurrence register's
    12/12-slice function-family row (**family-level corroboration per
    that register's own usage rules — instance-level cross-industry
    recurrence is not claimed**); E3 = the record's own industries
    assertion (`metadata.industries`); E4 = the bulk distinctness sweep;
    E5 = this CR.
  - **Curated specialist roles** (24 records without domain/function
    metadata): E1 = the curated seed (TAXONOMY.md class); E2 =
    cross-catalog corroboration — the requires-edge target is published
    and admitted in `dea-catalog-skills` (CR-DEA-SKL-03; EVIDENCE.md §5);
    E3/E4 = the distinctness-register cluster argument where the role is
    registered, else the bulk sweep / the curation generality argument;
    E5 = this CR.

## Distinctness sweep (E4 base)

The sweep runs over all 1,252 records before promotion: normalized-name
collisions, id collisions and (domain, function, seniority) tuple
collisions. **Outcome: 0 collisions across all three checks**; the outcome
table is appended to `docs/distinctness-register.md` (Bulk sweep section).
The per-cluster manual arguments remain the E4 evidence for the specialist
roles they cover.

## Review recording (GOVERNANCE.md §4)

- **Semantic review** (definition quality, taxonomy fit, MECE): held by
  Emmanuel A. Otchere — backed by the zero-collision sweep and the
  taxonomy-class fit asserted at ingestion.
- **Architectural review** (relationship correctness, cross-catalog
  resolution): held by Emmanuel A. Otchere — `check_cross_catalog_refs.py`
  green (0 failures; every `skills:` target resolves into the admitted
  skills corpus).

**Scope and limits (stated plainly):** this is an owner-directed bulk
review. Instance-level multi-slice recurrence was not individually
demonstrated per record; the E2 stage for batch roles cites family-level
corroboration, exactly as the family register's usage rules prescribe. A
later evidence pass may revisit individual records; the ladder is
amendable by later CRs and this CR does not foreclose that.

## Acceptance criteria

1. `scripts/promote_roles.py` completes: 1,242 promoted; sweep reports 0
   collisions; `docs/distinctness-register.md` carries the bulk-sweep
   outcome table.
2. `scripts/validate_entities.py`: 1,252/1,252 schema-valid.
3. `scripts/check_cross_catalog_refs.py`: 0 failures, 0 warnings.
4. `scripts/validate_ingestion.py` still green (batch/manifest untouched;
   collision-count ledger unchanged).
5. `CATALOG.yaml`: `counts: {entities: 1252, canonical: 1252}`, status
   `active`; every entity entry active v0.2.0 at its id-derived path.
6. CI green (validate-allocation, validate-entities, validate-ingestion).

## NOT-List

- Does NOT change record ids, slugs, shards or paths (ROL-24 layout
  preserved).
- Does NOT touch `relationships[]`: edge lifecycle (`status: proposed`)
  and edge provenance are the relationship-instance lifecycle, out of
  scope for this entity admission.
- Does NOT edit the ingestion CSV or manifest; the collision-count ledger
  is unchanged.
- Does NOT claim instance-level cross-industry recurrence anywhere — E2
  for batch roles is family-level per the register's usage rules; E3 cites
  the record's own industries assertion.
- Does NOT supersede the per-cluster manual distinctness arguments; the
  bulk sweep complements them.
