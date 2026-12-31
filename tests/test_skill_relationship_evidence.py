from pathlib import Path

from scripts.audit_skill_relationship_evidence import summarize


def test_classifies_reference_existence_and_granularity_without_promoting():
    root = Path("tests/fixtures/role_skill_evidence").resolve()
    (root / "industries").mkdir(parents=True, exist_ok=True)
    (root / "industries/telecom.yaml").write_text("id: telecom\n", encoding="utf-8")

    report = summarize([
        ("role-discovery.yaml", {
            "id": "roles:role-discovery",
            "relationships": [{
                "id": "roles:rel-discovery",
                "target_id": "skills:skill-discovery",
                "relationship_type": "requires",
                "status": "proposed",
                "rationale": "Generated from batch row",
                "provenance": {
                    "type": "discovery",
                    "reference": "industries/telecom.yaml",
                    "asserted_by": "catalog-seed",
                    "verification_status": "unverified",
                },
            }],
        }),
        ("role-manual.yaml", {
            "id": "roles:role-manual",
            "relationships": [{
                "id": "roles:rel-manual",
                "target_id": "skills:skill-manual",
                "relationship_type": "requires",
                "status": "proposed",
                "provenance": {
                    "type": "manual",
                    "verification_status": "unverified",
                },
            }],
        }),
        ("role-invalid.yaml", {
            "id": "roles:role-invalid",
            "relationships": [{
                "id": "roles:rel-invalid",
                "target_id": "skills:skill-invalid",
                "relationship_type": "requires",
                "status": "proposed",
                "provenance": {
                    "type": "discovery",
                    "reference": "../outside.yaml",
                    "verification_status": "unverified",
                },
            }],
        }),
    ], root)

    assert report["relationship_instances"] == 3
    assert report["reference_class"] == {
        "industry_slice_context": 1,
        "missing": 1,
        "other_repository_path": 1,
    }
    assert report["reference_resolution"] == {
        "invalid_path": 1,
        "not_provided": 1,
        "repository_file_exists": 1,
    }
    assert len(report["unresolved_reference_records"]) == 2
    assert report["relationship_status"] == {"proposed": 3}
    assert report["provenance_verification_status"] == {"unverified": 3}
    assert "do not establish source independence" in report["interpretation_limit"]
