#!/usr/bin/env python3
"""Classify Role -> Skill relationship provenance references without judging evidence sufficiency.

This is a descriptive path/granularity audit. A resolvable file is not proof
that the file independently supports a specific relationship. No source
records or lifecycle fields are modified.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parent.parent
MISSING = {"<missing>", "<empty>"}


def _value(value: Any) -> str:
    if value is None:
        return "<missing>"
    if isinstance(value, str) and not value.strip():
        return "<empty>"
    return str(value).strip()


def _reference_class(reference: str) -> str:
    if reference in MISSING:
        return "missing"
    parsed = urlparse(reference)
    if parsed.scheme in {"http", "https"} and parsed.netloc:
        return "external_uri"
    path = Path(reference)
    parts = path.parts
    if parts and parts[0] == "industries":
        return "industry_slice_context"
    if parts and parts[0] == "ingestion":
        return "ingestion_artifact"
    if parts and parts[0] == "entities":
        return "entity_record"
    if parts and parts[0] == "change-requests":
        return "change_request"
    return "other_repository_path"


def _resolve_reference(root: Path, reference: str) -> str:
    if reference in MISSING:
        return "not_provided"
    parsed = urlparse(reference)
    if parsed.scheme in {"http", "https"} and parsed.netloc:
        return "external_not_fetched"
    candidate = (root / reference).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return "invalid_path"
    return "repository_file_exists" if candidate.is_file() else "repository_file_missing"


def summarize(records: list[tuple[str, dict]], root: Path) -> dict:
    relationships: list[dict[str, str]] = []
    malformed: list[str] = []
    root = root.resolve()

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
            reference = _value(provenance.get("reference"))
            relationships.append({
                "source_path": source_path,
                "source_id": source_id,
                "relationship_id": _value(rel.get("id")),
                "target_id": target_id,
                "status": _value(rel.get("status")),
                "rationale": _value(rel.get("rationale")),
                "provenance_type": _value(provenance.get("type")),
                "provenance_verification_status": _value(provenance.get("verification_status")),
                "provenance_reference": reference,
                "provenance_asserted_by": _value(provenance.get("asserted_by")),
                "reference_class": _reference_class(reference),
                "reference_resolution": _resolve_reference(root, reference),
            })

    class_counts = Counter(x["reference_class"] for x in relationships)
    resolution_counts = Counter(x["reference_resolution"] for x in relationships)
    type_class_counts: dict[str, dict[str, int]] = {}
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for item in relationships:
        type_class_counts.setdefault(item["provenance_type"], {})
        key = item["reference_class"]
        type_class_counts[item["provenance_type"]][key] = (
            type_class_counts[item["provenance_type"]].get(key, 0) + 1
        )
        grouped[item["provenance_reference"]].append(item)

    reference_groups = [
        {"reference": ref, "count": len(items),
         "reference_class": items[0]["reference_class"],
         "reference_resolution": items[0]["reference_resolution"]}
        for ref, items in sorted(grouped.items(), key=lambda pair: (-len(pair[1]), pair[0]))
    ]
    exceptions = [
        item for item in relationships
        if item["reference_resolution"] in {
            "not_provided", "repository_file_missing", "invalid_path"
        }
    ]
    samples = []
    for ref, items in sorted(grouped.items()):
        if items[0]["reference_class"] != "missing":
            samples.extend(items[:2])
    return {
        "scope": "Role relationships where relationship_type == requires and target_id starts with skills:",
        "relationship_instances": len(relationships),
        "distinct_source_roles": len({x["source_id"] for x in relationships}),
        "distinct_target_skill_ids": len({x["target_id"] for x in relationships}),
        "relationship_status": dict(sorted(Counter(x["status"] for x in relationships).items())),
        "provenance_type": dict(sorted(Counter(x["provenance_type"] for x in relationships).items())),
        "provenance_verification_status": dict(sorted(Counter(x["provenance_verification_status"] for x in relationships).items())),
        "reference_class": dict(sorted(class_counts.items())),
        "reference_resolution": dict(sorted(resolution_counts.items())),
        "reference_class_by_provenance_type": {
            key: dict(sorted(value.items())) for key, value in sorted(type_class_counts.items())
        },
        "reference_groups": reference_groups,
        "unresolved_reference_records": exceptions,
        "reference_samples": samples[:30],
        "malformed_source_records": sorted(set(malformed)),
        "interpretation_limit": (
            "Reference existence and path class do not establish source independence, "
            "granularity, or evidentiary sufficiency for the specific relationship."
        ),
    }


def load_records(root: Path) -> list[tuple[str, dict]]:
    result = []
    for path in sorted((root / "entities").rglob("*.yaml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        result.append((path.relative_to(root).as_posix(), doc if isinstance(doc, dict) else {}))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    report = summarize(load_records(args.root), args.root)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 1 if report["malformed_source_records"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
