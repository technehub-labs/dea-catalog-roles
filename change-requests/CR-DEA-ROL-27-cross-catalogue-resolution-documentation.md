# CR-DEA-ROL-27: Cross-Catalogue Resolution Documentation

**Status:** Proposed (this PR)  
**Scope:** Clarify the interpretation of Role catalogue cross-catalogue dependency declarations.

## 1. Objective

Keep the dependency manifest and its explanatory documentation aligned with the current publication state of the Actor and Skill partner catalogues. Distinguish entity publication from relationship-instance resolution.

## 2. Changes

- Replace the obsolete dependency-manifest header that described the relationship declarations as being defined by an OpenDEAM v0.3.0 model.
- Identify OpenDEA metamodel 1.0.0 as the normative relationship-semantics release and retain the separate catalogue compatibility metadata value v0.3.0.
- Clarify that the Skills catalogue publishes canonical Skill identities; unresolved status means the Role catalogue's references have not been reconciled and validated as a complete cross-catalogue contract.
- Clarify that the Actors catalogue publishes canonical Actor identities; unresolved status means no validated Actor-to-Role fulfilment assertion set has been admitted and reconciled.
- Align the README explanation with those distinctions.

## 3. Semantic boundaries

This change does not:
- mark either dependency as resolved;
- create or imply an Actor–Role assignment;
- create or imply Skill possession or proficiency;
- change Role or partner-catalogue entity records;
- change catalogue identity, status, counts or generated indexes;
- change the OpenDEAM allocation pointer, vendored schema or normative metamodel version.

The canonical Actor–Role relationship remains `dea:fulfills`, directed Actor → Role, with temporal context and required provenance. Its inverse view is `dea:fulfilled-by` from Role → Actor. A published Actor record is not evidence of an assignment.

## 4. Validation

The repository's existing dependency and catalogue validation remains authoritative. This CR changes explanatory metadata only; it does not relax validation or alter dependency-resolution outcomes.
