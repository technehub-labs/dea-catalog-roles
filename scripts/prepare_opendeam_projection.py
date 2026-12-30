#!/usr/bin/env python3
"""Validate a root-model allocation event and render this catalogue's pointer."""
from __future__ import annotations
import argparse, hashlib, json, os, re, subprocess, sys
from pathlib import Path
from typing import Any
import yaml

EVENT_TYPE = "opendeam-allocation-projection"

class EventError(ValueError):
    """Raised when a repository-dispatch event is invalid or misdirected."""

def _normalise_repository(repository: str) -> str:
    value = repository.strip().removesuffix(".git")
    if "/" not in value:
        value = f"technehub-labs/{value}"
    parts = value.split("/")
    if len(parts) != 2 or not all(parts):
        raise EventError(f"invalid repository name: {repository!r}")
    return value.lower()


def _expected_entity_ids(model: dict[str, Any], repository: str) -> list[str]:
    entities = model.get("allocation", {}).get("entities")
    if not isinstance(entities, list):
        raise EventError("root model must contain allocation.entities")
    target = _normalise_repository(repository)
    selected = [
        entry.get("entity_id") for entry in entities
        if isinstance(entry, dict)
        and entry.get("catalog_repo") is not None
        and _normalise_repository(str(entry.get("catalog_repo"))) == target
    ]
    if not selected or any(not isinstance(item, str) or not item for item in selected):
        raise EventError(f"root model has no valid allocation for {repository}")
    return sorted(set(selected))

def validate_event(event: dict[str, Any], *, repository: str,
                   model: dict[str, Any], checked_out_sha: str) -> dict[str, Any]:
    if event.get("action") != EVENT_TYPE:
        raise EventError(f"unexpected repository_dispatch action: {event.get('action')!r}")
    payload = event.get("client_payload")
    if not isinstance(payload, dict):
        raise EventError("event client_payload must be a mapping")
    required = ("event_id", "root_model_version", "root_model_ref",
                "root_model_commit_sha", "source_run_id", "target_repository", "entity_ids")
    missing = [key for key in required if key not in payload]
    if missing:
        raise EventError(f"event payload is missing required fields: {', '.join(missing)}")
    if _normalise_repository(str(payload["target_repository"])) != _normalise_repository(repository):
        raise EventError(f"event target {payload['target_repository']!r} does not match {repository!r}")
    version = str(model.get("model", {}).get("version", "")).strip()
    if not version or payload["root_model_version"] != version:
        raise EventError("event root_model_version does not match checked-out model.version")
    if payload["root_model_ref"] != f"v{version}":
        raise EventError("event root_model_ref is not the version tag for the checked-out model")
    commit_sha = str(payload["root_model_commit_sha"])
    if checked_out_sha.lower() != commit_sha.lower():
        raise EventError("checked-out root model commit does not match event root_model_commit_sha")
    expected_ids = _expected_entity_ids(model, repository)
    if not isinstance(payload["entity_ids"], list) or payload["entity_ids"] != expected_ids:
        raise EventError("event entity_ids do not exactly match this catalogue's root-model allocation")
    identity = {
        "root_model_version": version, "root_model_ref": payload["root_model_ref"],
        "root_model_commit_sha": commit_sha, "source_run_id": str(payload["source_run_id"]),
        "target_repository": repository, "entity_ids": sorted(payload["entity_ids"]),
    }
    expected_id = hashlib.sha256(json.dumps(identity, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    if payload["event_id"] != expected_id or not re.fullmatch(r"[0-9a-f]{64}", str(payload["event_id"])):
        raise EventError("event_id does not match the canonical SHA-256 event payload")
    return payload

def prepare_projection(event_file: Path, model_file: Path, checkout: Path, pointer_file: Path, repository: str) -> bool:
    event = json.loads(event_file.read_text(encoding="utf-8"))
    model = yaml.safe_load(model_file.read_text(encoding="utf-8"))
    sha = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
    payload = validate_event(event, repository=repository, model=model, checked_out_sha=sha)
    version_file = checkout / "VERSION"
    if version_file.is_file() and version_file.read_text(encoding="utf-8").strip() != str(model["model"]["version"]):
        raise EventError("checked-out root model VERSION does not match model.version")
    sys.path.insert(0, str(checkout / "scripts"))
    from project_catalogue_allocation import project_pointer, render_pointer
    from sync_catalogue_pointer_metadata import sync_catalogue_status
    pointer = yaml.safe_load(pointer_file.read_text(encoding="utf-8"))
    catalog_file = pointer_file.parent / "CATALOG.yaml"
    catalog = yaml.safe_load(catalog_file.read_text(encoding="utf-8"))
    projected = project_pointer(model, pointer, repository)
    projected = sync_catalogue_status(catalog, projected)
    rendered = render_pointer(projected, str(model["model"]["version"]))
    if rendered == pointer_file.read_text(encoding="utf-8"):
        print(f"UNCHANGED: {pointer_file} already reflects {payload['root_model_ref']}")
        return False
    pointer_file.write_text(rendered, encoding="utf-8")
    print(f"UPDATED: {pointer_file} from {payload['root_model_ref']} (event {payload['event_id']})")
    return True

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--event-file", type=Path, required=True)
    parser.add_argument("--model-file", type=Path, default=Path(".opendeam/model/opendeam-model.yaml"))
    parser.add_argument("--root-checkout", type=Path, default=Path(".opendeam"))
    parser.add_argument("--pointer-file", type=Path, default=Path("metamodel-pointer.yaml"))
    parser.add_argument("--repository", default=os.environ.get("GITHUB_REPOSITORY"), help="Exact owner/repository for this catalogue")
    args = parser.parse_args()
    if not args.repository:
        parser.error("--repository is required (or set GITHUB_REPOSITORY)")
    try:
        prepare_projection(args.event_file, args.model_file, args.root_checkout, args.pointer_file, args.repository)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
