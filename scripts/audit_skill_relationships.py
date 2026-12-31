#!/usr/bin/env python3
"""Audit Role -> Skill relationship status and provenance without changing source records.

This is a descriptive source audit, not a CR-024 conformance validator and not
an admission/production-eligibility decision. It deliberately keeps target
identity, relationship lifecycle, and provenance as separate dimensions.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent


def _value(value: Any) -> str:
    if value is None:
        return "<missing>"
    if isinstance(value, str) and not value.strip():
        return "<empty>"
    return str(value).strip()


def summarize(records: list[tuple[str, dict]]) -> dict:
    relationships = []
    malformed = []
    for source_path, record in records:
        if not isinstance(record, dict):
            malformed.append(source_path)
            continue
        source_id = _value(record.get("id"))
        rels = record.get("relationships") or []
        if not isinstance(rels, list):
            malformed.append(source_path)
            continue
        for rel in rels:
            if not isinstance(rel, dict):
                malformed.append(source_path)
                continue
            if rel.get("relationship_type") != "requires":
                continue
            target_id = _value(rel.get("target_id"))
            if not target_id.startswith("skills:"):
                continue
            provenance = rel.get("provenance")
            if not isinstance(provenance, dict):
                provenance = {}
            relationships.append({
                "source_path": source_path,
                "source_id": source_id,
                "relationship_id": _value(rel.get("id")),
                "target_id": target_id,
                "status": _value(rel.get("status")),
                "provenance_type": _value(provenance.get("type")),
                "provenance_verification_status": _value(provenance.get("verification_status")),
                "provenance_reference": _value(provenance.get("reference")),
                "provenance_asserted_by": _value(provenance.get("asserted_by")),
            })

    def counts(field: str) -> dict:
        return dict(sorted(Counter(item[field] for item in relationships).items()))

    # Surface exception rows for owner review. Do not infer or repair missing
    # evidence, and do not treat a "manual" source type as verified.
    manual_records = [
        item for item in relationships if item["provenance_type"] == "manual"
    ]
    missing_reference_records = [
        item for item in relationships
        if item["provenance_reference"] in {"<missing>", "<empty>"}
    ]

    return {
        "scope": "Role relationships where relationship_type == requires and target_id starts with skills:",
        "relationship_instances": len(relationships),
        "distinct_source_roles": len({x["source_id"] for x in relationships}),
        "distinct_target_skill_ids": len({x["target_id"] for x in relationships}),
        "relationship_status": counts("status"),
        "provenance_type": counts("provenance_type"),
        "provenance_verification_status": counts("provenance_verification_status"),
        "manual_provenance_records": manual_records,
        "missing_reference_records": missing_reference_records,
        "missing_or_empty": {
            "relationship_id": sum(x["relationship_id"] in {"<missing>", "<empty>"} for x in relationships),
            "relationship_status": sum(x["status"] in {"<missing>", "<empty>"} for x in relationships),
            "provenance_object": sum(
                x["provenance_type"] == "<missing>" and
                x["provenance_verification_status"] == "<missing>" and
                x["provenance_reference"] == "<missing>" and
                x["provenance_asserted_by"] == "<missing>"
                for x in relationships
            ),
            "provenance_type": sum(x["provenance_type"] in {"<missing>", "<empty>"} for x in relationships),
            "provenance_verification_status": sum(
                x["provenance_verification_status"] in {"<missing>", "<empty>"} for x in relationships
            ),
            "provenance_reference": sum(x["provenance_reference"] in {"<missing>", "<empty>"} for x in relationships),
            "provenance_asserted_by": sum(x["provenance_asserted_by"] in {"<missing>", "<empty>"} for x in relationships),
        },
        "malformed_source_records": sorted(set(malformed)),
    }


def load_records(root: Path) -> list[tuple[str, dict]]:
    result = []
    for path in sorted((root / "entities").rglob("*.yaml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(doc, dict):
            result.append((path.relative_to(root).as_posix(), doc))
        else:
            result.append((path.relative_to(root).as_posix(), {}))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    report = summarize(load_records(args.root))
    print(json.dumps(report, indent=2, sort_keys=True))
    return 1 if report["malformed_source_records"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
