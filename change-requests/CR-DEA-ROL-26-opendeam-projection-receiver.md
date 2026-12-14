# CR-DEA-ROL-26: OpenDEAM Allocation Projection Receiver

**Status:** Proposed (this PR)  
**Scope:** Catalogue-side receiver onboarding for the root-model release fan-out.

## 1. Objective

Install the agreed receiver in the Role catalogue so a published OpenDEAM allocation event produces a deterministic, reviewable catalogue-side projection pull request.

## 2. Event and source verification

The receiver accepts only the opendeam-allocation-projection repository-dispatch event. Before projection it verifies:
- the target repository is exactly the receiving catalogue repository (`GITHUB_REPOSITORY`);
- the checked-out source commit equals root_model_commit_sha;
- the source model version, VERSION file and event semantic version agree;
- the event tag is the vX.Y.Z representation of that model version;
- sorted event entity IDs exactly match this repository's allocation in the checked-out root model; and
- the deterministic SHA-256 event ID matches the canonical event fields.

Invalid, stale, incomplete or misdirected events fail closed.

## 3. Projection and pull-request boundary

The receiver is repository-generic: it derives its target identity from `GITHUB_REPOSITORY`, normalises short root-model catalogue slugs to the `technehub-labs` owner, and compares full owner/repository identities rather than repository slugs alone. The receiver checks out the root repository's exact event commit and invokes its canonical scripts/project_catalogue_allocation.py implementation through scripts/prepare_opendeam_projection.py. It does not duplicate the projection algorithm.

Only metamodel-pointer.yaml is included in the generated pull request. Existing catalogue-owned fields are preserved by the canonical projector. The workflow does not write directly to the default branch.

The event's OpenDEAM root-model version is an allocation-source pin. It is not the OpenDEA metamodel release version. This receiver does not update CATALOG.yaml or its catalog.metamodel_version field. That field records the OpenDEA metamodel release (currently governed separately from the OpenDEAM root-model version) and remains under the catalogue's own release/generation process.

## 4. Idempotency and retry

The workflow serializes processing by event ID. The generated pull request is deterministic for a given source event, and a repeated event produces no pointer change once the projection is current. The PR branch includes the event ID to avoid collisions between distinct source runs.

## 5. Validation

Automated tests cover a valid event and reject wrong event types, target repositories, model versions, model refs, source commit SHAs, entity sets and event IDs. The receiver's CI also runs existing Role entity and cross-catalogue validation gates.

## 6. Out of scope

- No direct mutation of metamodel-pointer.yaml or CATALOG.yaml on the default branch.
- No change to catalogue-owned status or Role records.
- No change to the OpenDEA metamodel release version.
- No change to the reusable allocation validator pin in this receiver-installation PR. That pin advances only after the generated pointer has been reviewed and merged.
- Actor–Role fulfilment semantics remain governed separately by dea-metamodel#222.
