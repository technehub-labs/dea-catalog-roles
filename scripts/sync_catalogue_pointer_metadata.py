#!/usr/bin/env python3
"""Synchronize and validate catalogue-owned metadata in the Role metamodel pointer."""
from __future__ import annotations

import argparse
import copy
from pathlib import Path
from typing import Any

import yaml


class PointerMetadataError(ValueError):
    """Raised when catalogue metadata is missing or inconsistent."""


def _catalogue_status(catalog: dict[str, Any]) -> str:
    block = catalog.get("catalog")
    if not isinstance(block, dict):
        raise PointerMetadataError("CATALOG.yaml must contain a catalog mapping")
    status = block.get("status")
    if not isinstance(status, str) or not status.strip():
        raise PointerMetadataError("CATALOG.yaml must declare a non-empty catalog.status")
    return status.strip()


def sync_catalogue_status(catalog: dict[str, Any], pointer: dict[str, Any]) -> dict[str, Any]:
    """Return a pointer copy with only catalog.status synchronized from CATALOG.yaml."""
    if not isinstance(pointer.get("catalog"), dict):
        raise PointerMetadataError("metamodel-pointer.yaml must contain a catalog mapping")
    result = copy.deepcopy(pointer)
    result["catalog"]["status"] = _catalogue_status(catalog)
    return result


def validate_catalogue_status(catalog: dict[str, Any], pointer: dict[str, Any]) -> None:
    """Fail if the pointer's catalogue-owned status differs from CATALOG.yaml."""
    expected = _catalogue_status(catalog)
    pointer_catalog = pointer.get("catalog")
    if not isinstance(pointer_catalog, dict):
        raise PointerMetadataError("metamodel-pointer.yaml must contain a catalog mapping")
    actual = pointer_catalog.get("status")
    if actual != expected:
        raise PointerMetadataError(
            f"catalogue status drift: CATALOG.yaml declares {expected!r}, "
            f"metamodel-pointer.yaml declares {actual!r}"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path("CATALOG.yaml"))
    parser.add_argument("--pointer", type=Path, default=Path("metamodel-pointer.yaml"))
    parser.add_argument("--check", action="store_true", help="Validate without writing")
    args = parser.parse_args()

    try:
        catalog = yaml.safe_load(args.catalog.read_text(encoding="utf-8"))
        original_text = args.pointer.read_text(encoding="utf-8")
        pointer = yaml.safe_load(original_text)
        if not isinstance(catalog, dict) or not isinstance(pointer, dict):
            raise PointerMetadataError("catalog and pointer documents must be YAML mappings")
        if args.check:
            validate_catalogue_status(catalog, pointer)
            print("OK: catalogue publication status matches CATALOG.yaml")
            return 0
        updated = sync_catalogue_status(catalog, pointer)
        if updated != pointer:
            first_line = original_text.splitlines()[0] if original_text.splitlines() else ""
            header = first_line + "\n" if first_line.startswith("# Allocation projection from OpenDEAM ") else ""
            args.pointer.write_text(
                header + yaml.safe_dump(updated, sort_keys=False, allow_unicode=True),
                encoding="utf-8",
            )
            print(f"UPDATED: {args.pointer} catalogue status from {args.catalog}")
        else:
            print(f"UNCHANGED: {args.pointer} catalogue status already matches {args.catalog}")
        return 0
    except (OSError, yaml.YAMLError, PointerMetadataError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
