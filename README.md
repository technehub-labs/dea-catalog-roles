# OpenDEA Role Catalogue

> A governed, evidence-led reference catalogue of enterprise Roles: the responsibilities, accountabilities and required competencies that connect an organisation's operating model to the people, teams, systems and AI agents that perform its work.

[![OpenDEAM entity](https://img.shields.io/badge/OpenDEAM-ROL-2457A7)](https://technehub-labs.github.io/metamodel/?entity=ROL)
[![OpenDEA schema](https://img.shields.io/badge/schema%20metamodel-1.0.0-64748b)](https://github.com/technehub-labs/dea-metamodel)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)

**Repository:** `technehub-labs/dea-catalog-roles`  
**Entity:** Role (`ROL`) · `dea:entity-role`  
**OpenDEAM allocation:** L3 · `L3-people-skills-culture`  
**Root-model allocation pin:** OpenDEAM v0.9.5  
**Catalogue compatibility metadata:** `v0.3.0` in `CATALOG.yaml`  
**Vendored schema metamodel version:** `1.0.0`  
**Catalogue record:** `CATALOG.yaml`  
**Normative entity contract:** [Role schema](schemas/role.schema.json)

---

## 1. What this repository is

The OpenDEA Role Catalogue publishes governed, machine-readable definitions of **enterprise Roles**. It provides a reusable reference for describing the responsibilities and accountabilities an enterprise needs to organise, govern and deliver its work, together with the Skills required to fulfil those responsibilities and the Actors that may fulfil them.

A Role is an enduring enterprise construct. It is not the person currently doing a job, a vacancy in an organisation chart, a job title copied from a labour-market source, or a competency in isolation. It describes a recognisable bundle of responsibilities and required Skills that can be allocated to an eligible Actor in an organisational context.

This separation makes Role useful across organisational structures, operating models and delivery arrangements. The same Role definition can be used in different organisational units, instantiated in different positions, or fulfilled by different kinds of Actor without changing the identity of the Role itself.

The catalogue is therefore more than a list of occupations. It is a semantic reference asset connecting **organisational accountability, competency requirements and work execution**.

### Why a Role catalogue matters

Enterprises need to answer distinct but connected questions:

- **What work and accountability must be covered?** Roles describe responsibility-bearing constructs.
- **What competencies are required?** Skills express the competencies a Role requires.
- **Who or what performs the work?** Actors represent the performers that fulfil Roles.
- **Where does accountability sit?** Organisational context and operating-model design locate Roles within the enterprise.
- **How is work carried out?** Processes, procedures, controls and services provide the operational context in which Roles act.
- **How can work be redesigned?** Separating Role from Actor allows responsibilities to be reassigned across human, team, system and AI-enabled execution models without conflating the responsibility with its current performer.

A consistent Role vocabulary supports organisation design, workforce and competency planning, responsibility allocation, operating-model design, process and procedure engineering, governance, control design and agentic transformation.

## 2. Role as an enterprise concept

OpenDEAM identifies Role as the entity `ROL`, allocated to L3 `people-skills-culture`. The pinned Role schema describes it as:

> A defined set of required Skills and responsibilities that an Actor fulfills within an Organizational Unit.

This definition has several implications:

1. **Responsibility-bearing:** a Role is defined by the responsibilities and accountabilities associated with it, not merely by its label.
2. **Competency-informed:** the Skills associated with a Role express what an eligible performer needs to know or be able to do.
3. **Performer-independent:** the Role exists as a modelled construct independently of the Actor currently fulfilling it.
4. **Contextual:** a Role is fulfilled within an organisational context; its identity is not the same thing as the organisational unit or position in which it is allocated.
5. **Reusable:** one Role definition can be referenced by multiple organisational arrangements and assignments.
6. **Governable:** Role definitions can be classified, evidenced, reviewed, versioned, admitted and eventually deprecated or retired.

The catalogue records the reusable Role definition. It does not, by itself, constitute an organisation chart, workforce database, job-evaluation scheme, access-control policy or live assignment register.

### Placement in the OpenDEA metamodel

Role is a normative profile entity in the metamodel registry, allocated to Layer L3 and placed in the OpenDEAM `L3-people-skills-culture` building block. It is not a person, team, job title or position. It is the responsibility-bearing construct that defines what must be discharged and which Skills are required.

The adjacent Actor entity is also in L3, but is allocated to `L3-work-organization`. Actor represents the performer; Role represents the responsibilities and required competencies that the performer fulfils. This is a cross-building-block relationship within the same metamodel layer, not a reason to merge the two concepts.

The root-model allocation pin (`v0.9.3`), the catalogue's compatibility metadata (`v0.3.0` in `CATALOG.yaml`) and the vendored schema's normative `metamodel_version` (`1.0.0`) are separate version fields. They must not be treated as interchangeable release numbers. The current `metamodel-pointer.yaml` carries the generated allocation and lifecycle projection; it does not contain the catalogue compatibility field.

## 3. Distinguishing Role from related concepts

These concepts are related, but they are not interchangeable.

| Concept | What it represents | How it relates to Role |
|---|---|---|
| **Role (ROL)** | A defined set of responsibilities and required Skills | The responsibility-bearing construct governed by this catalogue |
| **Actor (AC)** | A performer, such as a person, team, system or AI agent | An Actor fulfils a Role |
| **Skill (SKL)** | A competency an Actor possesses or must develop | A Role requires Skills |
| **Business Capability** | An enterprise's ability to achieve a defined business effect | Roles contribute to the people, accountability and work arrangements through which capabilities are realised |
| **Business Process** | A structured sequence of work that produces an outcome | Roles may be responsible for, participate in or govern process work |
| **Procedure** | A more prescriptive account of how work is to be performed, including domain knowledge, methods, controls and decision logic | Roles may hold responsibilities, decision rights and execution duties within procedures |
| **Organisational Unit** | An organisational grouping or locus of accountability | Provides organisational context in which Roles may be established and fulfilled |
| **Position** | An authorised organisational allocation or instance of a Role, where the organisation models positions explicitly | Connects a reusable Role definition to a particular organisational establishment; it is not the Role itself |
| **Outcome** | A result or effect sought or produced by enterprise activity | Role responsibilities contribute to achieving, protecting or assuring outcomes |

### Role, Actor and Position

The distinction is especially important:

- A **Role** describes the responsibilities and required competencies.
- An **Actor** is the entity that performs or fulfils those responsibilities.
- A **Position**, where used by an organisation, represents an authorised place or allocation in its organisational establishment to which a Role may be assigned and an Actor appointed.

For example, *Enterprise Architect* is a Role. A named employee or an authorised team fulfilling that responsibility is an Actor. A particular Enterprise Architect position in an organisation's structure is an allocation of that Role. Changes to the incumbent need not change the Role definition.

### Role and Skill

A Skill is not a Role. A Skill describes a competency; a Role combines responsibilities with the competencies required to fulfil them. One Role may require several Skills, and the same Skill may be required by multiple Roles. Skill possession and Role fulfilment are also different assertions: an Actor may possess a Skill without being assigned to a Role that requires it.

### Role and Business Capability

A Business Capability describes what the enterprise is able to accomplish. A Role describes a responsibility-bearing construct that may contribute to the people, accountability and execution arrangements needed to realise that capability. A Role is not a smaller form of Business Capability, and a capability should not be represented as a job or Role.

## 4. Immediate relationships in the metamodel

Role is a **normative profile entity** in the OpenDEA metamodel, allocated to **Layer L3**. In the OpenDEAM root model it is placed in the `L3-people-skills-culture` building block. Actor is also an L3 entity, but it belongs to `L3-work-organization`. The distinction is intentional: the Role describes the responsibility and competency requirements; the Actor is the performer that may fulfil it.

Role's immediate metamodel neighbours are Skill and Actor. The core relationship registry also permits Role to participate directly in execution relationships with Business Process, Business Function, Behavior and Orchestration. The diagram separates the two first-order catalogue relationships from those execution relationships.

```mermaid
flowchart LR
    SKL["Skill (SKL)<br/>L3 · People, Skills & Culture"]
    ROL["Role (ROL)<br/>L3 · People, Skills & Culture"]
    ACT["Actor (AC)<br/>L3 · Work Organization"]
    BP["Business Process"]
    BF["Business Function"]
    BH["Behavior / Orchestration"]

    SKL -->|"required by<br/>dependency · 0..N : 0..N"| ROL
    ROL -->|"fulfilled by<br/>realization · 1 : 0..N"| ACT
    ROL -->|"performs<br/>execution relationship"| BP
    ROL -->|"performs<br/>execution relationship"| BF
    ROL -->|"performs<br/>execution relationship"| BH

    classDef focal fill:#e8f2ff,stroke:#2457a7,color:#142b4d,stroke-width:2px
    classDef adjacent fill:#f4f6f8,stroke:#68778a,color:#253247
    class ROL focal
    class SKL,ACT,BP,BF,BH adjacent
```

| Adjacent entity | Relationship | Direction and declaration | Interpretation |
|---|---|---|---|
| **Skill (SKL)** | Required by Role | Skill → Role · dependency · `0..N : 0..N` | A Role may require multiple Skills, and a Skill may be required by multiple Roles. The inverse direction is Role `requires` Skill. |
| **Actor (AC)** | Role fulfilled by Actor | Role → Actor · realization · `1 : 0..N` | A Role may be fulfilled by one or more Actors. The metamodel registry expresses the inverse view as Actor `fulfills` Role. |
| **Business Process (BP)** | Performs | Role → Business Process | A Role may be associated with execution of a process. This is distinct from the Actor who fulfils the Role. |
| **Business Function / Behavior / Orchestration** | Performs | Role → the relevant execution entity | The core relationship registry allows Role to participate in these execution contexts; a specific instance must be asserted and governed rather than inferred from the Role definition. |

The `required by` and `fulfilled by` labels and cardinalities are declared in the OpenDEAM root-model relationship set. In the normative OpenDEA relationship registry, the Role-to-Skill direction is represented by `dea:requires` (Role → Skill), and the Actor-to-Role direction by `dea:fulfills` (Actor → Role), with inverse `dea:fulfilled-by`. The two views describe the same edges from opposite ends; they must not be counted as separate relationships.

### SKL → ROL: Skill is required by Role

This dependency expresses the competency requirements of a Role. It connects the Role definition to the Skills an eligible performer needs to possess or develop.

The many-to-many cardinality means a Role can require multiple Skills and a Skill can be required by multiple Roles. It does not assert that an Actor fulfilling the Role has already demonstrated every required Skill. Skill possession, proficiency and assessment are separate assertions that require their own evidence and governance.

The Skills catalogue owns Skill identities and definitions. This repository references those identities; it does not define or govern Skill records.

### ROL → AC: Role is fulfilled by Actor

This realization relationship connects the reusable Role construct to the Actor or Actors that fulfil it. It is performer-neutral: the Actor catalogue accommodates human, team, system, AI-agent and hybrid performer types.

A Role definition can exist before an Actor is assigned to it, and the same Role may be fulfilled by different Actors in different organisational contexts or periods. A Role record does not, by itself, establish a live appointment or assignment. The Actors catalogue owns Actor identities and definitions; this repository does not create or govern Actor records.

### Role and execution

Role is not itself a process, and it is not the performer. The `performs` relationship provides a way to describe a Role's participation in process, function or behaviour execution. Where an Actor fulfils that Role, the model can distinguish the responsibility-bearing context from the party actually performing the work.

For example, an Enterprise Architect Role may participate in an architecture governance process. A named employee Actor may fulfil that Role and perform the relevant process work. The example does not assert that the catalogue currently contains a live fulfilment assignment or process relationship.

### Worked example: Enterprise Architect

The catalogue contains an [Enterprise Architect Role](entities/v1-alpha/e/roles:role-enterprise-architect/roles:role-enterprise-architect.yaml). Its record describes enterprise-wide architecture coherence and includes a proposed `requires` relationship to `skills:skill-enterprise-architecture`.

This illustrates the semantic chain:

1. **Role definition:** Enterprise Architect describes a responsibility-bearing construct.
2. **Skill requirement:** the Role requires enterprise-architecture competency. The Role does not own or redefine the Skill.
3. **Actor fulfilment:** an eligible human, team or other Actor may fulfil the Role in an organisational context. The fulfilment must be asserted separately.
4. **Process execution:** the Role may participate in architecture governance work; an Actor performs the process.
5. **Evidence and governance:** the catalogue's evidence rating supports confidence in the Role definition; it is not evidence that a particular Actor has been appointed or has demonstrated the required Skill.

The example makes the distinction explicit: **the Role says what responsibility is to be discharged; the Actor says who or what fulfils it; the Skill says what competency is required.**

### From a Role definition to downstream architecture artefacts

A Role record is the reusable definition, not the operational assignment or execution record. A governed implementation separates these stages:

1. **Define the responsibility:** publish the Role identity and definition in this catalogue, including its classification, lifecycle, evidence and version.
2. **Declare competency requirements:** use `dea:requires` from Role to Skill. Skill identifiers resolve against the Skills catalogue; this repository does not duplicate Skill definitions.
3. **Establish fulfilment:** when a performer is assigned, assert canonical `dea:fulfills` from Actor to Role. The relationship is temporal and provenance-required; `dea:fulfilled-by` is its inverse view. The Actor identity resolves against the Actors catalogue.
4. **Formalise work and accountability:** downstream capability, process, procedure, control and service artefacts reference the Role where their own schemas and relationship contracts permit. The Role provides the responsibility context; the Actor remains the performer.
5. **Record execution and assurance:** execution is represented separately (for example, Actor or Role `dea:performs` a Business Process). Measurements may target Actor or Role through `dea:measures-subject`; they do not replace assignment, execution or evidence records.

For an Enterprise Architect, the Role definition establishes architecture responsibilities and required Skills. An Actor fulfils that Role for a governed period and within the Role's organisational context. Architecture governance processes and procedures then reference the Role for responsibility and decision context, while execution records identify the Actor and the work performed. Measurements can assess the Role or Actor against defined Metrics. This makes the catalogue definition usable in downstream architecture artefacts without turning the Role record into a live workforce or execution system.

### Relationship publication and resolution

The relationship declarations in [`dependencies.yaml`](dependencies.yaml) describe the catalogue's cross-repository contracts. Both partner catalogues publish canonical identities: the Actors catalogue indexes nine Actor records, and the Skills catalogue publishes its canonical Skill identities.

For Skills, all Skill identifiers referenced by the published Role records now resolve against the Skills catalogue's canonical entity index. The cross-catalogue validator completed with zero failures and zero warnings on 2026-12-30 (main commit `5b617797817e90aa39157645b1abb2a96022cc9f`; Actions run `52721366896`). The SKL → ROL dependency is therefore recorded as `resolved` for the published reference set. This does not assert that an Actor possesses or has demonstrated a required Skill.

For Actors, publication makes stable performer identities available, but it does not create an assignment. The canonical relationship is Actor → Role `dea:fulfills`, with inverse Role → Actor `dea:fulfilled-by`. A fulfilment assertion is resolved only when it is explicitly recorded with temporal context and required provenance, then validated. No such Actor-to-Role assertion set has yet been admitted, so the ROL → AC dependency remains `unresolved`.

The Skills catalogue remains authoritative for Skill identities and definitions; the Actors catalogue remains authoritative for Actor identities and definitions. Cross-catalogue validation and governed relationship instances, rather than prose or a diagram, determine whether each dependency is resolved.

See [`dependencies.yaml`](dependencies.yaml), [`GOVERNANCE.md`](GOVERNANCE.md) and the partner catalogues for the current coordination state.

## 5. Role in the wider enterprise architecture

The two first-order relationships above are the normative relationships declared for Role by the pinned model. In enterprise architecture, Roles also participate in broader contexts. The following view explains those usage relationships; it is **illustrative and contextual, not an extension of the normative OpenDEAM relationship vocabulary**.

```mermaid
flowchart TB
    subgraph ORG["Organisation and accountability"]
        OU["Organisational Unit"]
        POS["Position / authorised allocation"]
        ROL["Role"]
        ACT["Actor"]
        OU -. "organisational context" .-> ROL
        POS -. "allocates" .-> ROL
        ACT -. "fulfils" .-> ROL
    end

    subgraph DESIGN["Enterprise design"]
        CAP["Business Capability"]
        PROC["Business Process"]
        SOP["Business Procedure"]
        OUT["Outcome"]
    end

    subgraph COMP["Competency"]
        SKL["Skill"]
    end

    SKL -->|"required by · normative"| ROL
    ROL -. "contributes to capability realisation" .-> CAP
    ROL -. "responsibility / participation" .-> PROC
    ROL -. "authority / execution responsibility" .-> SOP
    PROC -. "produces or contributes to" .-> OUT
    SOP -. "guides controlled execution toward" .-> OUT

    classDef role fill:#e8f2ff,stroke:#2457a7,stroke-width:2px,color:#142b4d
    class ROL role
```

This view helps architecture, operations and organisational-design practitioners reason about how responsibility is distributed across the enterprise:

- **Capability design:** identify the roles, responsibilities and competencies needed to establish and sustain a capability.
- **Process design:** assign responsibility for process ownership, activities, decisions, approvals and operational performance.
- **Procedure design:** make the authority, knowledge, decision rights, controls and execution responsibilities explicit.
- **Outcome accountability:** identify which Roles are accountable for achieving, maintaining or assuring intended outcomes.
- **Organisation design:** place Roles in organisational contexts and establish authorised allocations without embedding incumbent identities in reusable Role definitions.

The exact relationship types, cardinalities and ownership contracts for these adjacent concepts are governed by their respective metamodel definitions and catalogues, not inferred from this illustration.

## 6. Relevance to agentic and human-machine operating models

Role provides a stable responsibility and accountability reference when an enterprise changes how work is performed.

An Actor may be a human, team, software system, AI agent or an authorised hybrid arrangement. This allows an enterprise to distinguish:

- the responsibility that must be discharged;
- the competency requirements associated with that responsibility;
- the performer authorised or assigned to fulfil it;
- the procedure, policy and control constraints governing execution; and
- the evidence needed to demonstrate that the work was performed appropriately.

For agentic operating environments, this distinction is essential. An AI agent is an Actor, not a Role. An Agent Skill is not automatically equivalent to an enterprise Skill. An Agentic Operating Procedure (AOP) is not a Role definition. A Role can provide the responsibility, authority and accountability context within which an agent is permitted to act, while the applicable agent, skill, procedure, delegation and assurance models define how that execution is configured and governed.

The catalogue therefore supports the design of human-led, automated and agentic operating arrangements without assuming that every Role should or can be delegated to an AI agent.

## 7. Classification and taxonomy

[`TAXONOMY.md`](TAXONOMY.md) defines five mutually exclusive primary classes. A Role has exactly one primary class; additional tags may express cross-cutting characteristics such as technical or governance orientation.

| Primary class | Meaning | Illustrative examples |
|---|---|---|
| `leadership` | Sets direction and is accountable for domain outcomes | CTO, Head of Architecture, Domain Owner |
| `governance` | Constrains, oversees or reviews the shape and conduct of other enterprise entities | Architecture Board Member, Guardrail Owner |
| `functional` | Delivers a business capability end-to-end | Product Owner, Process Owner, Service Manager |
| `technical` | Realises technology and data artefacts | Enterprise Architect, Solution Architect, Platform Engineer |
| `enablement` | Enables and supports others in performing their Roles | Coach, Trainer, Community Lead |

### Seniority and other facets

Seniority is represented as a classification facet, not as a separate primary Role class. The current vocabulary in [`TAXONOMY.md`](TAXONOMY.md) defines six bands:

| Band | Level | General interpretation |
|---|---:|---|
| Associate | 1 | Executes defined tasks under supervision while developing domain competence |
| Professional | 2 | Delivers independently within established practice |
| Senior | 3 | Handles complex or ambiguous work and reviews others' output |
| Lead | 4 | Directs a team or practice area and owns team outcomes |
| Principal | 5 | Sets standards and direction across a domain as a deep specialist |
| Executive | 6 | Owns domain strategy, investment and organisational design |

Records may also carry domain, function, organisational-unit alignment and industry evidence facets. These facets support discovery, analysis and classification. They do not change Role identity or create new first-order relationship types.

## 8. Catalogue contents and how to use them

The catalogue contains canonical Role records and the supporting research, evidence and governance assets needed to interpret and maintain them.

| Asset | Purpose |
|---|---|
| [`CATALOG.yaml`](CATALOG.yaml) | Catalogue envelope, entity counts and index of published Role records |
| [`entities/v1-alpha/`](entities/v1-alpha/) | Machine-readable Role instances |
| [`schemas/role.schema.json`](schemas/role.schema.json) | Role record schema vendored from the pinned metamodel |
| [`metamodel-pointer.yaml`](metamodel-pointer.yaml) | Entity identity, allocation and pinned model reference |
| [`dependencies.yaml`](dependencies.yaml) | Normative cross-catalogue dependency declarations |
| [`TAXONOMY.md`](TAXONOMY.md) | Primary Role classes, seniority vocabulary and classification conventions |
| [`EVIDENCE.md`](EVIDENCE.md) | Evidence sources, ratings, provenance and admission expectations |
| [`GOVERNANCE.md`](GOVERNANCE.md) | Change control, review responsibilities and acceptance requirements |
| [`INDUSTRIES.md`](INDUSTRIES.md) and [`industries/`](industries/) | Industry discovery registers and demand lists |
| [`ingestion/`](ingestion/) | Governed bulk-discovery source data and integrity manifest |
| [`docs/distinctness-register.md`](docs/distinctness-register.md) | Recorded distinctness assessments |
| [`change-requests/`](change-requests/) | Formal catalogue change requests and their history |
| [`contributions/`](contributions/) | Contribution and review queue |
| [`scripts/`](scripts/) | Validation, cross-reference checks and controlled materialisation tooling |

### Finding and interpreting a Role

1. Start with `CATALOG.yaml` to discover the published entity identifiers and file paths.
2. Open the corresponding YAML record under `entities/v1-alpha/`.
3. Read the Role's name, description, lifecycle status, tags and relationships.
4. Interpret relationship assertions using the pinned schema and [`dependencies.yaml`](dependencies.yaml).
5. Assess the evidence rating and provenance in the record, using [`EVIDENCE.md`](EVIDENCE.md) for the rating definitions.
6. Use [`TAXONOMY.md`](TAXONOMY.md) to interpret primary class and seniority facets.

A catalogue entry is a governed reference definition, not proof that an enterprise has established the Role, appointed an Actor, assessed the required Skills or achieved the outcomes associated with it.

## 9. Catalogue scale and coverage

The repository contains two different populations which must not be conflated:

| Measure | Current recorded value | Interpretation |
|---|---:|---|
| Published catalogue entities | 1,252 | Entity records indexed in `CATALOG.yaml` |
| Canonical catalogue entities | 1,252 | Records counted as canonical by the catalogue envelope |
| Bulk ingestion candidates | 6,000 | Candidate rows in the governed discovery batch; not an additional 6,000 published canonical records |
| Bulk discovery slices | 12 | Industry slices represented in the 6,000-row batch |
| Domains per bulk slice | 30 | Discovery domains represented in the batch |
| Primary taxonomy classes | 5 | Classes defined in `TAXONOMY.md` |
| Seniority bands | 6 | Levels defined in `TAXONOMY.md` |

These figures describe different stages and dimensions of the catalogue. The 6,000-row ingestion batch is a research and materialisation source; the 1,252 count is the published catalogue index. The taxonomy's batch distribution tables describe the batch population and must not be read as counts of canonical published records.

The industry programme is maintained separately from the bulk batch. Its registers record scope, discovery status, evidence and demand for partner catalogues. Industry occurrence is evidence for recurrence and specialisation boundaries; it does not make an enterprise-general Role an industry-owned entity.

For authoritative current counts, consult `CATALOG.yaml` and the source registers rather than copying metrics into downstream systems.

## 10. Evidence, discovery and canonical admission

The catalogue follows an evidence-led method. Established role taxonomies, job architectures, organisational-design literature and enterprise sources are used as evidence, not copied as templates. A source may corroborate that responsibilities recur; it does not determine the catalogue's naming, boundaries or classification.

[`EVIDENCE.md`](EVIDENCE.md) defines the E0–E5 evidence ladder:

| Rating | Meaning |
|---|---|
| E0 | Invented or single-source; not admissible |
| E1 | Identified in one source class; candidate only |
| E2 | Recurs across two independent source classes |
| E3 | Enterprise generality argued across industries or sectors |
| E4 | Distinctness argued against duplicates and near-duplicates |
| E5 | Reviewed and admitted as canonical |

The evidence rating and provenance for an individual Role are recorded on its entity record. The distinctness register records the relevant comparison arguments, and formal admission is recorded through the change-request history.

### Industry discovery

The industry discovery programme tests whether responsibilities recur across different enterprise contexts and helps identify genuine specialisation boundaries. It also produces demand signals for related catalogues, particularly Skills.

Industry is an evidence facet, not a first-order membership boundary. A Role is included because its responsibility is sufficiently general and distinct for the enterprise reference model, not merely because a particular industry uses a similar job title.

See [`INDUSTRIES.md`](INDUSTRIES.md) and the associated industry registers for current discovery scope and status.

## 11. Governance, lifecycle and quality controls

This repository governs Role catalogue content and its evidence and classification method. It does not own the underlying OpenDEAM semantic contract.

| Concern | Authority |
|---|---|
| Role entity and relationship semantics, record structure and relationship vocabulary | [`dea-metamodel`](https://github.com/technehub-labs/dea-metamodel) |
| Layer and building-block allocation, lifecycle vocabulary and root-model alignment | [`dea-architecture-framework`](https://github.com/technehub-labs/dea-architecture-framework) |
| Skill identities and definitions | [`dea-catalog-skills`](https://github.com/technehub-labs/dea-catalog-skills) |
| Actor identities and definitions | [`dea-catalog-actors`](https://github.com/technehub-labs/dea-catalog-actors) |
| Role instances, taxonomy, evidence and catalogue admission | This repository |

Changes to catalogue method, taxonomy, canonical admissions and removals follow the `CR-DEA-ROL` process in [`GOVERNANCE.md`](GOVERNANCE.md). Role records are validated against the vendored schema. The metamodel pointer is generated from the root-model fan-out and must not be hand-edited. Vendored schema changes require reconciliation with the metamodel through a governed change.

The repository's CI includes entity validation, allocation validation, ingestion integrity and cross-catalogue reference checks. A passing schema check establishes structural conformance; it does not by itself establish semantic quality, evidence sufficiency or cross-catalogue resolution.

### Lifecycle and publication status

The catalogue envelope currently reports `active` and 1,252 canonical entities. The metamodel pointer still reports `proposed` for the catalogue status, while its root-model lifecycle projection correctly reports `existing` from OpenDEAM v0.9.5. These are separate status dimensions: `CATALOG.yaml` owns catalogue publication status; OpenDEAM owns the Role entity lifecycle. The pointer discrepancy is tracked by proposed [CR-DEA-ROL-28](change-requests/CR-DEA-ROL-28-catalogue-status-pointer-conformance.md), which establishes a deterministic metadata synchronisation and drift gate without changing generated allocation fields.

The manifest's unresolved dependency state remains a coordination item. It must not be interpreted as evidence that no Actor records are published, nor as evidence that a particular Actor has been assigned to a Role. See Section 4 for the distinction between catalogue publication, identifier availability and an asserted fulfilment relationship.

## 12. Consuming this catalogue

The catalogue is intended for reuse by people, architecture methods, data pipelines and software tools.

| Consumer | Typical use |
|---|---|
| Enterprise architecture | Relate organisational responsibility to capabilities, processes, information systems and operating-model design |
| Organisation and workforce design | Establish reusable Role definitions, distinguish Roles from positions and identify competency requirements |
| HR and talent practices | Support role architecture, competency planning, learning pathways and workforce analysis |
| Process and procedure engineering | Assign ownership, execution, review, approval and control responsibilities |
| Risk, compliance and assurance | Clarify responsibility boundaries, oversight and segregation-of-duties design |
| Solution and platform architecture | Identify human, system and agent responsibilities around services and system functions |
| Agentic operating-model design | Establish responsibility and authority context for delegated work, while using the appropriate Actor, agent, skill, procedure and assurance models |
| Data and AI engineering | Ingest stable identifiers and structured Role records for graph, search, analytics and reasoning applications |

Consumers should reference stable entity identifiers rather than rely on display names as keys. They should retain version, lifecycle, evidence and provenance context where those fields affect the consuming use case. Cross-catalogue references should be treated according to their declared verification status.

## 13. Contributing and proposing Roles

New Role proposals must follow the evidence and governance method. A plausible job title or a single source is not sufficient for canonical admission.

A contribution should:

1. State the responsibility and accountability that make the Role distinct.
2. Explain why the concept is a Role rather than an Actor, Skill, Capability, Process, Position or organisational unit.
3. Identify independent evidence sources and the recurrence argument.
4. Establish enterprise generality or explain why the Role is intentionally specialised.
5. Assess distinctness against existing catalogue entries and adjacent responsibilities.
6. Propose the primary taxonomy class and relevant facets.
7. Identify required Skill references and, when available, Actor relationships without inventing partner-catalogue identifiers.
8. Provide provenance and the applicable evidence rating.
9. Pass schema, allocation, catalogue and cross-reference validation.
10. Record the admission and review outcomes through the formal change-request process.

Start with [`GOVERNANCE.md`](GOVERNANCE.md), [`EVIDENCE.md`](EVIDENCE.md), [`TAXONOMY.md`](TAXONOMY.md) and the [change-request index](change-requests/README.md).

## 14. Repository structure

```text
dea-catalog-roles/
├── CATALOG.yaml
├── metamodel-pointer.yaml
├── dependencies.yaml
├── schemas/
│   └── role.schema.json
├── entities/
│   └── v1-alpha/
├── TAXONOMY.md
├── EVIDENCE.md
├── GOVERNANCE.md
├── INDUSTRIES.md
├── industries/
├── ingestion/
├── docs/
│   └── distinctness-register.md
├── change-requests/
├── contributions/
├── scripts/
└── .github/
    └── workflows/
```

The tree is a navigational summary, not an exhaustive inventory of every workflow, register or supporting file.

## 15. Related repositories and references

### Normative model and architecture

- [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel) — entity definitions, relationship contracts, schemas and semantic vocabulary.
- [DEA Architecture Framework](https://github.com/technehub-labs/dea-architecture-framework) — OpenDEAM root model, layer and building-block allocation, lifecycle and model governance.
- [OpenDEA Metamodel Explorer](https://technehub-labs.github.io/metamodel/?entity=ROL) — inspect the Role entity in the model.

### Related entity catalogues

- [Skills Catalogue](https://github.com/technehub-labs/dea-catalog-skills) — competency definitions required by Roles.
- [Actors Catalogue](https://github.com/technehub-labs/dea-catalog-actors) — performers that fulfil Roles.
- [Business Capabilities Catalogue](https://github.com/technehub-labs/dea-catalog-business-capabilities) — enterprise abilities to which Roles contribute.
- [Processes Catalogue](https://github.com/technehub-labs/dea-catalog-processes) — enterprise work and process context in which Roles participate.

### Repository governance

- [Change Requests](change-requests/README.md)
- [Governance](GOVERNANCE.md)
- [Evidence method](EVIDENCE.md)
- [Role taxonomy](TAXONOMY.md)
- [Industry discovery](INDUSTRIES.md)
- [Cross-catalogue dependencies](dependencies.yaml)

---

## License

Apache 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
