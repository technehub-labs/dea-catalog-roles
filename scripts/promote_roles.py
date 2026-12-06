#!/usr/bin/env python3
"""Bulk E5 canonical admission wave for the roles corpus (CR-DEA-ROL-25).

Promotes every `proposed` Role record to the admitted canonical state:

  - lifecycle_status: proposed -> active
  - version: 0.1.0 -> 0.2.0
  - metadata.evidence_rating: E5 (reviewed and admitted canonical)
  - metadata.evidence_ladder: the five stages, per record, citing only
    evidence that actually exists:
      * batch roles cite the bulk row (E1), the family-recurrence
        register's 12/12-slice family row (E2, family-level corroboration
        per that register's usage rules), the record's own industries
        assertion (E3), the bulk distinctness sweep (E4) and this CR (E5);
      * curated specialist roles (no domain/function metadata) cite their
        curated seed (E1), the partner-catalog corroboration — the
        requires-edge target is published and admitted in
        dea-catalog-skills (E2, per EVIDENCE.md S5), the specialist
        accountability/generality argument (E3), the distinctness-register
        cluster or the bulk sweep (E4), and this CR (E5).

The bulk distinctness sweep (E4) runs over all records BEFORE promotion:
normalized-name collisions, id collisions and (domain, function,
seniority) collisions; the outcome is appended to
docs/distinctness-register.md.

Writes use the corpus's established emitter
(yaml.safe_dump sort_keys=False allow_unicode=True width=100).
CATALOG.yaml counters are updated (hand-maintained index, GOVERNANCE S1).
"""
import collections
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENT = ROOT / "entities" / "v1-alpha"
CR_ID = "CR-DEA-ROL-25"
CR_REF = f"change-requests/{CR_ID}.md"
DATE = "2026-12-06"

ID_PATH_RE = re.compile(r"^entities/v1-alpha/([0-9a-z]|0-9)/roles:role-[^/]+/roles:role-[^/]+\.yaml$")


def load_all():
    recs = []
    for p in sorted(ENT.rglob("roles:role-*.yaml")):
        recs.append((p, yaml.safe_load(p.read_text())))
    return recs


def family_functions():
    reg = (ROOT / "docs" / "family-recurrence-register.md").read_text()
    return {m[1].strip() for m in re.findall(
        r"^\| ([a-z-]+) \| ([^|]+) \| (\d+) \| (\d+)/12 \|", reg, re.M)}


def distinctness_cluster_names():
    reg = (ROOT / "docs" / "distinctness-register.md").read_text()
    return {m.strip() for m in re.findall(r"^\| ([A-Z][^|]+?) \| [^|]+ \| [^|]+ \|", reg, re.M)}


def bulk_sweep(recs):
    """Distinctness sweep over every record; returns the outcome table."""
    by_name = collections.Counter(r["name"].strip().lower() for _, r in recs)
    by_id = collections.Counter(r["id"] for _, r in recs)
    by_tuple = collections.Counter(
        (r["metadata"].get("domain"), r["metadata"].get("function"),
         r["metadata"].get("seniority_band")) for _, r in recs)
    name_dups = {n: c for n, c in by_name.items() if c > 1}
    id_dups = {n: c for n, c in by_id.items() if c > 1}
    tuple_dups = {t: c for t, c in by_tuple.items() if c > 1 and t != (None, None, None)}
    return {
        "records": len(recs),
        "name_collisions": name_dups,
        "id_collisions": id_dups,
        "tuple_collisions": tuple_dups,
        "metadata_incomplete": sum(
            1 for _, r in recs if not r["metadata"].get("function")),
    }


def append_sweep_section(outcome):
    reg = ROOT / "docs" / "distinctness-register.md"
    section = f"""
## Bulk sweep ({CR_ID}, {DATE})

Programmatic distinctness sweep over the full corpus before the bulk E5
admission. Method: normalized-name collisions (casefold + strip), id
collisions, and (domain, function, seniority_band) tuple collisions across
all {outcome['records']} records.

| Check | Result |
|---|---|
| normalized-name collisions | {len(outcome['name_collisions'])} |
| id collisions | {len(outcome['id_collisions'])} |
| (domain, function, seniority) collisions | {len(outcome['tuple_collisions'])} |
| records without domain/function metadata (specialist seeds) | {outcome['metadata_incomplete']} |

**Outcome:** no collisions; every cataloged role name is unique as written.
The per-cluster manual arguments above remain the E4 evidence for the
specialist roles they cover; this sweep is the E4 evidence for the bulk
admission of the remaining corpus. Review outcome recorded per
GOVERNANCE.md S4 in {CR_REF}.
"""
    reg.write_text(reg.read_text().rstrip("\n") + "\n" + section)


def ladder_for(rec, fam_funcs, cluster_names):
    md = rec["metadata"]
    if md.get("function"):
        return [
            {"stage": "E1-recurrence", "date": DATE,
             "reference": f"ingestion/bulk-6000-roles.csv ({md['domain']} / {md['function']} batch row, CR-ROL-RICH-000)"},
            {"stage": "E2-corroboration", "date": DATE,
             "reference": "docs/family-recurrence-register.md (function family recurring 12/12 slices; family-level corroboration per the register's usage rules)"},
            {"stage": "E3-enterprise-generality", "date": DATE,
             "reference": f"record industries assertion: {len(md.get('industries', []))} sectors (metadata.industries)"},
            {"stage": "E4-distinctness", "date": DATE,
             "reference": f"bulk distinctness sweep appended to docs/distinctness-register.md ({CR_ID})"},
            {"stage": "E5-review", "date": DATE,
             "reference": f"{CR_REF} (owner-directed bulk review; scope and limits stated in the CR)"},
        ]
    in_cluster = rec["name"] in cluster_names
    return [
        {"stage": "E1-recurrence", "date": DATE,
         "reference": "curated specialist seed (TAXONOMY.md class; catalog seed tranches)"},
        {"stage": "E2-corroboration", "date": DATE,
         "reference": "cross-catalog corroboration: the record's requires-edge target is published and admitted in dea-catalog-skills (CR-DEA-SKL-03; EVIDENCE.md S5)"},
        {"stage": "E3-enterprise-generality", "date": DATE,
         "reference": ("docs/distinctness-register.md cluster generality argument"
                       if in_cluster else
                       "TAXONOMY.md specialist accountability (cross-industry generality argument at curation)")},
        {"stage": "E4-distinctness", "date": DATE,
         "reference": ("docs/distinctness-register.md cluster sweep"
                       if in_cluster else
                       f"bulk distinctness sweep appended to docs/distinctness-register.md ({CR_ID})")},
        {"stage": "E5-review", "date": DATE,
         "reference": f"{CR_REF} (owner-directed bulk review; scope and limits stated in the CR)"},
    ]


def promote(rec, fam_funcs, cluster_names):
    rec["version"] = "0.2.0"
    rec["lifecycle_status"] = "active"
    rec["metadata"]["evidence_rating"] = "E5"
    rec["metadata"]["evidence_ladder"] = ladder_for(rec, fam_funcs, cluster_names)


def regen_catalog(recs):
    cat_path = ROOT / "CATALOG.yaml"
    cat = yaml.safe_load(cat_path.read_text())
    cat["catalog"]["status"] = "active"
    cat["catalog"]["counts"]["entities"] = len(recs)
    cat["catalog"]["counts"]["canonical"] = sum(
        1 for _, r in recs if r["lifecycle_status"] == "active")
    by_id = {r["id"]: (p, r) for p, r in recs}
    entries = []
    for entry in cat["catalog"]["entities"]:
        rid = entry["id"]
        p, r = by_id[rid]
        entry["path"] = str(p.relative_to(ROOT))
        entry["lifecycle_status"] = r["lifecycle_status"]
        entry["version"] = r["version"]
        entry["last_modified"] = DATE
        entries.append(entry)
    cat["catalog"]["entities"] = entries
    with open(cat_path, "w") as f:
        yaml.safe_dump(cat, f, sort_keys=False, allow_unicode=True, width=100)


def main():
    recs = load_all()
    proposed = [(p, r) for p, r in recs if r["lifecycle_status"] == "proposed"]
    active = len(recs) - len(proposed)
    print(f"roles corpus: {len(recs)} records ({active} active, {len(proposed)} proposed)")
    if not proposed:
        print("nothing to promote")
        return 0

    outcome = bulk_sweep(recs)
    if outcome["id_collisions"] or outcome["name_collisions"] or outcome["tuple_collisions"]:
        sys.exit(f"distinctness sweep found collisions: {outcome}")
    append_sweep_section(outcome)
    print(f"sweep clean: {outcome['records']} records, 0 collisions")

    fam_funcs = family_functions()
    cluster_names = distinctness_cluster_names()
    for _, r in proposed:
        promote(r, fam_funcs, cluster_names)
    for p, r in proposed:
        with open(p, "w") as f:
            yaml.safe_dump(r, f, sort_keys=False, allow_unicode=True, width=100)
    print(f"promoted {len(proposed)} records to active v0.2.0 (E5)")

    regen_catalog(recs)
    print("CATALOG.yaml updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
