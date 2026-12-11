
import json
from pathlib import Path

from ai_interaction_log.audit_logger import save_audit_log


def test_audit_log_creation(monkeypatch, tmp_path):

    # Use a temporary folder for testing
    test_file = tmp_path / "audit_logger.py"

    monkeypatch.setattr(
        "ai_interaction_log.audit_logger.__file__",
        str(test_file)
    )

    # Generate audit record
    result = save_audit_log(
        "TEST005",
        "HIGH",
        "HUMAN_REVIEW_REQUIRED"
    )

    # Check returned record
    assert result["scenario_id"] == "TEST005"
    assert result["risk_level"] == "HIGH"
    assert result["escalation_status"] == "HUMAN_REVIEW_REQUIRED"
    assert "timestamp" in result

    # Check saved JSON file
    log_file = tmp_path / "audit_log.json"

    assert log_file.exists()

    with open(log_file, "r", encoding="utf-8") as file:
        records = json.load(file)

    assert len(records) == 1
    assert records[0]["scenario_id"] == "TEST005"
