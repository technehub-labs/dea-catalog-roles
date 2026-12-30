# CR-DEA-ROL-28: Catalogue Status Pointer Conformance

**Status:** Proposed (this PR)  
**Scope:** Reconcile the catalogue-owned publication status mirrored in `CATALOG.yaml` and `metamodel-pointer.yaml`, without conflating it with OpenDEAM entity lifecycle.

## 1. Objective

Remove the known catalogue-status disagreement between the authoritative catalogue envelope and the catalogue metadata carried in the generated metamodel pointer. Establish an executable conformance rule so the disagreement cannot silently recur.

## 2. Current state

- `CATALOG.yaml` declares `catalog.status: active`.
- `metamodel-pointer.yaml` declares `catalog.status: proposed`.
- The same pointer now correctly projects `metamodel.lifecycle_status: existing` and OpenDEAM `v0.9.5`.
- The canonical OpenDEAM allocation projector deliberately preserves catalogue-owned metadata and does not map root-model lifecycle onto `catalog.status`.
- The receiver contract preserves the catalogue-owned pointer fields; the generated allocation block must not be hand-edited.

The discrepancy is therefore not an OpenDEAM lifecycle conflict. It is stale catalogue-owned metadata in the pointer.

## 3. Decision

1. `CATALOG.yaml` is authoritative for the catalogue's own publication status.
2. `metamodel-pointer.yaml` mirrors that value under `catalog.status`.
3. `metamodel.lifecycle_status` remains exclusively sourced from the OpenDEAM root model and is not derived from `CATALOG.yaml`.
4. Allocation-bearing fields in the pointer remain generated only by the canonical OpenDEAM projector.
5. A catalogue-local metadata synchronisation step may set the non-allocation `catalog.status` field from `CATALOG.yaml`; it must not alter allocation fields.
6. CI must fail if the two catalogue-status values differ.

## 4. Scope

- Add a deterministic catalogue-pointer metadata synchroniser that reads `CATALOG.yaml` and updates only `metamodel-pointer.yaml:catalog.status`.
- Add a validator and tests proving that status equality is enforced and that the synchroniser leaves `metamodel` allocation fields unchanged.
- Integrate the validation into the standing CI workflow.
- Apply the synchroniser to bring the current pointer status to `active`.
- Clarify the governance rule so catalogue-owned pointer metadata and root-model allocation fields have distinct update authorities.

## 5. Non-goals

- No change to OpenDEAM v0.9.5, Role's `existing` lifecycle, layer or building-block allocation.
- No change to the catalogue's canonical entity population, catalogue status in `CATALOG.yaml`, metamodel compatibility version or vendored schema version.
- No change to Actor–Role or Role–Skill relationship semantics.
- No manual edits to generated allocation fields.

## 6. Acceptance criteria

1. The pointer's `catalog.status` equals `CATALOG.yaml`'s `catalog.status`.
2. The pointer's `metamodel.lifecycle_status` remains equal to the OpenDEAM root-model lifecycle.
3. The synchroniser changes only the catalogue-owned status field.
4. Tests cover matching status, stale status, missing status and preservation of allocation fields.
5. CI executes the conformance validator and passes.
6. The README describes the two status dimensions and their authorities accurately.

## 7. Related work

- Role reconciliation: issue #45.
- Canonical allocation projector: `dea-architecture-framework` PR #37.
- Receiver onboarding: CR-DEA-ROL-26.
