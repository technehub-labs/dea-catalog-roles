from scripts.audit_skill_relationships import summarize


def test_summarize_separates_relationship_status_and_provenance():
    records = [
        ("role-a.yaml", {
            "id": "roles:role-a",
            "relationships": [
                {
                    "id": "roles:rel-a",
                    "target_id": "skills:skill-a",
                    "relationship_type": "requires",
                    "status": "proposed",
                    "provenance": {
                        "type": "discovery",
                        "reference": "research/source-a",
                        "asserted_by": "catalog-seed",
                        "verification_status": "unverified",
                    },
                },
                {
                    "id": "roles:rel-b",
                    "target_id": "skills:skill-b",
                    "relationship_type": "requires",
                    "status": "active",
                    "provenance": {
                        "type": "manual",
                        "reference": "review/record-b",
                        "asserted_by": "reviewer",
                        "verification_status": "verified",
                    },
                },
                {
                    "id": "roles:rel-c",
                    "target_id": "actors:actor-c",
                    "relationship_type": "requires",
                    "status": "active",
                },
            ],
        }),
    ]

    report = summarize(records)
    assert report["relationship_instances"] == 2
    assert report["distinct_source_roles"] == 1
    assert report["distinct_target_skill_ids"] == 2
    assert report["relationship_status"] == {"active": 1, "proposed": 1}
    assert report["provenance_type"] == {"discovery": 1, "manual": 1}
    assert report["provenance_verification_status"] == {"unverified": 1, "verified": 1}
    assert report["missing_or_empty"]["relationship_status"] == 0
    assert report["malformed_source_records"] == []


def test_missing_provenance_is_reported_not_invented():
    report = summarize([
        ("role-a.yaml", {
            "id": "roles:role-a",
            "relationships": [{
                "id": "roles:rel-a",
                "target_id": "skills:skill-a",
                "relationship_type": "requires",
                "status": "planned",
            }],
        }),
    ])
    assert report["relationship_instances"] == 1
    assert report["provenance_type"] == {"<missing>": 1}
    assert report["provenance_verification_status"] == {"<missing>": 1}
    assert report["missing_or_empty"]["provenance_object"] == 1


def test_non_skill_and_non_requires_relationships_are_excluded():
    report = summarize([
        ("role-a.yaml", {
            "id": "roles:role-a",
            "relationships": [
                {"target_id": "skills:skill-a", "relationship_type": "supports", "status": "active"},
                {"target_id": "actors:actor-a", "relationship_type": "requires", "status": "active"},
            ],
        }),
    ])
    assert report["relationship_instances"] == 0
