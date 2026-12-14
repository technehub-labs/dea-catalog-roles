import hashlib
import json
import pytest
from scripts.prepare_opendeam_projection import EVENT_TYPE, EventError, validate_event

MODEL = {
    "model": {"version": "0.9.3"},
    "allocation": {"entities": [{"entity_id": "dea:entity-role", "catalog_repo": "dea-catalog-roles"}]},
}

def make_event():
    identity = {
        "root_model_version": "0.9.3",
        "root_model_ref": "v0.9.3",
        "root_model_commit_sha": "a" * 40,
        "source_run_id": "12345",
        "target_repository": "technehub-labs/dea-catalog-roles",
        "entity_ids": ["dea:entity-role"],
    }
    event_id = hashlib.sha256(json.dumps(identity, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return {"action": EVENT_TYPE, "client_payload": {"event_id": event_id, **identity}}

def test_accepts_matching_published_model_event():
    payload = validate_event(make_event(), repository="technehub-labs/dea-catalog-roles",
                             model=MODEL, checked_out_sha="a" * 40)
    assert payload["root_model_ref"] == "v0.9.3"

@pytest.mark.parametrize("mutation", [
    lambda event: event.update(action="wrong-event"),
    lambda event: event["client_payload"].update(target_repository="technehub-labs/other"),
    lambda event: event["client_payload"].update(root_model_version="0.9.2"),
    lambda event: event["client_payload"].update(root_model_ref="v0.9.2"),
    lambda event: event["client_payload"].update(root_model_commit_sha="b" * 40),
    lambda event: event["client_payload"].update(entity_ids=["dea:entity-skill"]),
    lambda event: event["client_payload"].update(event_id="0" * 64),
])
def test_rejects_misdirected_or_inconsistent_events(mutation):
    event = make_event()
    mutation(event)
    with pytest.raises(EventError):
        validate_event(event, repository="technehub-labs/dea-catalog-roles",
                       model=MODEL, checked_out_sha="a" * 40)
