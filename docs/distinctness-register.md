# Distinctness Register (E4 Sweep)

Per EVIDENCE.md §3, E4 requires a distinctness argument: a candidate is not
a duplicate or near-duplicate of another cataloged role. This register records
the sweep outcome per cluster. Review outcome recorded per GOVERNANCE.md §4.

## Cluster: compliance & assurance (swept 2026-10-27)

| Role | Accountability (one line) | Distinct from | Distinctness argument |
|---|---|---|---|
| Regulatory Compliance Manager | Enterprise conformance to sector regulation | Financial Crime Compliance Manager | Sector regulation generally (privacy, safety, prudential, market conduct) vs program-level AML/sanctions. Different evidence base, different control set; overlap only at regulatory-change intake. |
| Regulatory Compliance Manager | — | Data Protection Officer | All-of-regulation conformance vs personal-data protection specifically. DPO has statutory independence and data-subject-facing duties; RCM has none. |
| Regulatory Compliance Manager | — | Internal Auditor | Owning the compliance control environment (first/second line) vs independent assurance over all controls (third line). Different reporting lines by design. |
| Financial Crime Compliance Manager | AML/sanctions program | Data Protection Officer | Financial-crime detection and reporting vs personal-data protection; control sets are disjoint. |
| Internal Auditor | Independent assurance to the board | Data Protection Officer | Enterprise-wide control assurance vs data-protection advice and oversight; DPO independence is regulatory, auditor independence is governance-structural. |
| Clinical Governance Lead | Clinical quality & safety standards | Regulatory Compliance Manager | Clinical practice standards (peer/professional basis) vs sector regulation (legal basis). Corroborated only in health; both accountabilities exist separately in every health system. |

**Sweep outcome:** Regulatory Compliance Manager is distinct from all five
adjacent roles. No merges required. Sweep re-runs if a new role lands in the
cluster.

## Cluster: finance (swept 2026-10-27)

| Role | Accountability (one line) | Distinct from | Distinctness argument |
|---|---|---|---|
| Treasury Manager | Balance-sheet liquidity & funding | Public Finance Manager | Corporate treasury (funding, IR/FX exposure within limits) vs public budget cycle (appropriation, in-year control, legislative reporting). Different fiduciary basis; overlap only in cash management mechanics. |

**Sweep outcome:** distinct; no merge.

## Cluster: data & information (swept 2026-10-27)

| Role | Accountability (one line) | Distinct from | Distinctness argument |
|---|---|---|---|
| Data Architect | Enterprise data architecture | Health Information Manager | Data models, ownership boundaries, governance rules for data assets vs records governance (privacy, consent, coding integrity, release of information). HIM is accountable for records, DA for architecture. |

**Sweep outcome:** distinct; no merge.

## Cluster: experience & program (swept 2026-10-27)

| Role | Accountability (one line) | Distinct from | Distinctness argument |
|---|---|---|---|
| Patient Experience Manager | Patient/citizen feedback, service recovery, experience improvement | Service Designer | Operating and improving live services (feedback loops, complaint resolution) vs designing new or redesigned services (journeys, blueprints, prototypes). Different lifecycle stage of the same service. |
| Patient Experience Manager | — | Relationship Manager | Experience of a service population (aggregate measures, service recovery) vs commercial ownership of a named-account portfolio (P&L accountability). Different success criteria. |
| Patient Experience Manager | — | Citizen Services Operations Manager | Experience outcomes (satisfaction, service recovery) vs service delivery operations (queues, SLAs, caseload). PEM is accountable for how service feels; CSOM for whether it runs. |
| Population Health Program Manager | Health-outcome programs for a defined population | Process Owner | Program = temporary, outcome-targeted, multi-workstream change initiative vs process = standing, repeatable operational flow. Different object and horizon. |
| Population Health Program Manager | — | Change Initiative (model entity CHI) | Role vs initiative: the role persists across the programs it manages; an initiative is one instance. The ROL manages CHIs; it is not one. |
| Population Health Program Manager | — | Product Owner | Program portfolio accountability (epidemiological targets, population outcomes) vs single-product value maximization (backlog, increments). Different value measure. |

**Sweep outcome:** both candidates distinct from all adjacent roles; no merges. Service Designer vs Citizen Services Operations Manager boundary (design vs run) also clarified via the PEM/CSOM row. Sweep re-runs if a new role lands in the cluster.

## Cluster: commercial & sourcing (swept 2026-10-28)

| Role | Accountability (one line) | Distinct from | Distinctness argument |
|---|---|---|---|
| Procurement Manager | Sourcing and procurement cycle within procurement law/policy | Relationship Manager | Buys under governed sourcing rules (competitive process, contract law) vs owns commercial relationships for revenue. Opposite-direction money flow; different control environment. |
| Procurement Manager | — | Interconnect & Wholesale Manager | Buys goods/services for the enterprise's own operation vs sells/interconnects network capacity wholesale. Different side of the market. |
| Procurement Manager | — | Public Finance Manager | Transaction-level sourcing accountability vs enterprise budget-cycle accountability. PM executes within budget; PFM owns the budget. |

**Sweep outcome:** distinct; no merge.

## Cluster: design (swept 2026-10-28)

| Role | Accountability (one line) | Distinct from | Distinctness argument |
|---|---|---|---|
| Service Designer | End-to-end service design around user needs | Patient Experience Manager | Designs services (journeys, blueprints, prototypes) vs operates and improving live services (feedback, recovery). Already argued in the experience & program sweep; boundary reaffirmed. |
| Service Designer | — | Clinical Informaticist | Designs service journeys and delivery mechanics for users vs bridges clinical practice and technology (CDS design, EHR workflow, clinical safety). Different object (service vs clinical system). |
| Service Designer | — | Architect family | Designs the service as experienced (human-facing journey) vs architecture of systems realizing it. Complementary, not overlapping. |

**Sweep outcome:** distinct; no merge.

## Cluster: technical architecture (swept 2026-10-28)

| Role | Accountability (one line) | Distinct from | Distinctness argument |
|---|---|---|---|
| Security Architect | Security architecture: threat modeling, guardrails, control mapping | Enterprise Architect | Enterprise-wide coherence across all layers vs security domain specifically. EA subsumes security concerns at strategy level; SA owns their technical enforcement. |
| Security Architect | — | Solution Architect | Solution-scoped design within guardrails vs security guardrail design across solutions. SA sets constraints SlnA operates within. |
| Security Architect | — | Data Architect | Security controls and threat model vs data models and ownership. Overlap only at data-security boundary; accountabilities distinct. |

**Sweep outcome:** distinct; no merge.

## Cluster: operations (swept 2026-10-28)

| Role | Accountability (one line) | Distinct from | Distinctness argument |
|---|---|---|---|
| Network Operations Center Engineer | Monitors and operates the production network: fault detection, escalation, maintenance windows | Service Assurance Manager | Network-element operations (faults, availability of the network itself) vs end-to-end service quality (KPIs, degradation of the service as experienced). The NOC is a layer the assurance manager watches over. |
| NOC Engineer | — | Service Provisioning Manager | Operates the live network vs executes the order-to-service flow. Provisioning changes the network's configuration; NOC runs its steady state. |
| NOC Engineer | — | Platform Engineer | Network operations (telco/network domain) vs internal delivery-platform build and operation (infrastructure, pipelines, self-service). Different platform object. |
| Relationship Manager | Owns named-account commercial relationships and their P&L | Interconnect & Wholesale Manager | Customer-facing revenue relationships (portfolio P&L) vs carrier-to-carrier interconnect and wholesale settlement. Different counterparty class and commercial mechanics. |

**Sweep outcome:** distinct; no merge. (Relationship Manager row appended to the commercial & sourcing boundary set.)

## Candidate cluster: service request intake and triage (swept 2026-12-30)

**Candidate:** Service Request Triage Analyst (`roles:role-service-request-triage-analyst`; issue #58).  
**Accountability:** Classifies inbound service requests against published criteria, assesses priority within delegated rules, routes or recommends routing to the appropriate fulfilment path, and escalates ambiguous or exceptional cases. It does not own the service, approve every request, fulfil the request, or resolve specialist work.

| Candidate | Distinct from | Distinctness argument |
|---|---|---|
| Service Request Triage Analyst | IT Service Management Analyst | The existing Analyst analyses ITSM data and processes to inform planning and investment. The candidate makes bounded case-level classification, prioritisation and routing decisions on individual inbound requests. Different unit of work and decision output. |
| — | IT Service Management Operations Coordinator | The Coordinator schedules and records day-to-day ITSM activities. The candidate determines the appropriate category and fulfilment route for an individual request; it does not coordinate the wider operating calendar. |
| — | Citizen Services Operations Manager | The Manager owns citizen-facing service delivery, queues, caseload and service standards. The candidate performs an intake function within an operation and has no service-wide accountability or ownership of queue performance. |
| — | Service Provisioning Manager | The Manager owns the order-to-service fulfilment and activation chain. The candidate classifies and routes demand before fulfilment begins; it does not provision or activate the service. |
| — | Service Assurance Manager | The Manager owns live-service quality, assurance KPIs, monitoring and degradation management. The candidate handles incoming demand and routing, not ongoing service-quality assurance. |
| — | Service Designer | The Designer changes service journeys and delivery design. The candidate operates the established intake path against published criteria; design-time and steady-state responsibilities differ. |
| — | Patient Experience Manager | The Manager owns feedback, complaints, service recovery and experience improvement. The candidate classifies and routes incoming requests before fulfilment; it does not own experience outcomes or service recovery. |
| — | Service Assurance Auditor | The Auditor independently reviews assurance controls and records and tracks remediation. The candidate routes operational requests; it does not perform independent assurance. |

The current 1,252-record corpus has no normalized Role name or identifier for Service Desk Analyst, Service Request Analyst, Triage Analyst or Service Intake Analyst. The closest published roles above are adjacent, not equivalent on their current definitions.

**Evidence supporting the responsibility bundle (not title copying):**
- PeopleCert, ITIL 4 Service Request Management: https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil4-practices-service-request-management-3690
- UK Government, Support Hub Analyst: https://www.jobs.service.gov.uk/jobs/6afc5e1e55f177b7a1186ea7
- Guy's and St Thomas' NHS Foundation Trust, Referral & Scheduling Coordinator / Patient Access Coordinator: https://www.nhsjobs.com/job/UK/London/London/Guys_St_Thomas_NHS_Foundation_Trust/Administration/Administration-v8417175
- Salesforce, Key Workflows in IT Services: https://help.salesforce.com/s/articleView?id=service.it_srvcs_key_workflows.htm&language=en_US&type=5

**Sweep outcome:** distinct on the current catalogue corpus; no merge with an existing Role is indicated. E4 distinctness is supported. This is not an E5 admission: the candidate remains outside `CATALOG.yaml` pending the required review and a defensible cross-catalogue Skill requirement. The candidate must not be copied into the canonical entity set solely because the demand-side organisation needs an addressable Role.


## Pending clusters

- Claims Operations, Payments Operations, Citizen Services Operations:
  sweep at next admission from that set

## Bulk sweep (CR-DEA-ROL-25, 2026-12-06)

Programmatic distinctness sweep over the full corpus before the bulk E5
admission. Method: normalized-name collisions (casefold + strip), id
collisions, and (domain, function, seniority_band) tuple collisions across
all 1252 records.

| Check | Result |
|---|---|
| normalized-name collisions | 0 |
| id collisions | 0 |
| (domain, function, seniority) collisions | 0 |
| records without domain/function metadata (specialist seeds) | 34 |

**Outcome:** no collisions; every cataloged role name is unique as written.
The per-cluster manual arguments above remain the E4 evidence for the
specialist roles they cover; this sweep is the E4 evidence for the bulk
admission of the remaining corpus. Review outcome recorded per
GOVERNANCE.md S4 in change-requests/CR-DEA-ROL-25.md.
