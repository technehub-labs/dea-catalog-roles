from scripts.audit_skill_relationships import summarize


def test_manual_and_missing_reference_rows_are_exposed_for_review():
    report = summarize([
        ("role-manual.yaml", {
            "id": "roles:role-manual",
            "relationships": [{
                "id": "roles:rel-manual",
                "target_id": "skills:skill-manual",
                "relationship_type": "requires",
                "status": "proposed",
                "provenance": {
                    "type": "manual",
                    "reference": "review/evidence-123",
                    "asserted_by": "catalog-curator",
                    "verification_status": "unverified",
                },
            }],
        }),
        ("role-missing.yaml", {
            "id": "roles:role-missing",
            "relationships": [{
                "id": "roles:rel-missing",
                "target_id": "skills:skill-missing",
                "relationship_type": "requires",
                "status": "proposed",
                "provenance": {
                    "type": "discovery",
                    "asserted_by": "catalog-curator",
                    "verification_status": "unverified",
                },
            }],
        }),
    ])

    assert len(report["manual_provenance_records"]) == 1
    assert report["manual_provenance_records"][0]["relationship_id"] == "roles:rel-manual"
    assert report["manual_provenance_records"][0]["provenance_reference"] == "review/evidence-123"
    assert len(report["missing_reference_records"]) == 1
    assert report["missing_reference_records"][0]["relationship_id"] == "roles:rel-missing"
    assert report["missing_reference_records"][0]["provenance_reference"] == "<missing>"
    assert report["relationship_status"] == {"proposed": 2}
    assert report["provenance_verification_status"] == {"unverified": 2}
