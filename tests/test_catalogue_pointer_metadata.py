import copy

import pytest

from scripts.sync_catalogue_pointer_metadata import (
    PointerMetadataError,
    sync_catalogue_status,
    validate_catalogue_status,
)


CATALOG = {"catalog": {"status": "active"}}
POINTER = {
    "catalog": {"name": "Role", "repo": "technehub-labs/dea-catalog-roles", "status": "proposed"},
    "links": {"root_model": "https://github.com/technehub-labs/dea-architecture-framework"},
    "metamodel": {
        "entity_id": "dea:entity-role",
        "version": "v0.9.5",
        "lifecycle_status": "existing",
        "layer": "L3",
        "building_block": "L3-people-skills-culture",
    },
}


def test_synchronizes_only_catalogue_owned_status():
    original = copy.deepcopy(POINTER)
    updated = sync_catalogue_status(CATALOG, POINTER)
    assert updated["catalog"]["status"] == "active"
    assert updated["catalog"]["name"] == original["catalog"]["name"]
    assert updated["links"] == original["links"]
    assert updated["metamodel"] == original["metamodel"]
    assert POINTER == original


def test_validator_accepts_matching_status():
    updated = sync_catalogue_status(CATALOG, POINTER)
    validate_catalogue_status(CATALOG, updated)


def test_validator_rejects_stale_status():
    with pytest.raises(PointerMetadataError, match="catalogue status drift"):
        validate_catalogue_status(CATALOG, POINTER)


def test_rejects_missing_catalogue_status():
    with pytest.raises(PointerMetadataError, match="CATALOG.yaml"):
        sync_catalogue_status({"catalog": {}}, POINTER)


@pytest.mark.parametrize("bad_pointer", [{"metamodel": {}}, {"catalog": "not-a-mapping"}])
def test_rejects_missing_or_malformed_pointer_catalog_mapping(bad_pointer):
    with pytest.raises(PointerMetadataError, match="catalog mapping"):
        sync_catalogue_status(CATALOG, bad_pointer)


def test_rejects_malformed_catalog_mapping():
    with pytest.raises(PointerMetadataError, match="catalog mapping"):
        sync_catalogue_status({"catalog": "not-a-mapping"}, POINTER)
