
import json
from datetime import datetime, timezone
from pathlib import Path


def save_audit_log(scenario_id, risk_level, escalation_status):

    log_directory = Path(__file__).resolve().parent
    log_file = log_directory / "audit_log.json"

    audit_record = {
        "scenario_id": scenario_id,
        "risk_level": risk_level,
        "escalation_status": escalation_status,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    if log_file.exists():
        with open(log_file, "r", encoding="utf-8") as file:
            records = json.load(file)
    else:
        records = []

    records.append(audit_record)

    with open(log_file, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)

    return audit_record
