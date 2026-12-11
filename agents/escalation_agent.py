
from datetime import datetime, timezone


def handle_escalation(risk_result):

    risk_level = risk_result["risk_level"]

    if risk_level == "HIGH":
        return {
            "escalation_required": True,
            "escalation_status": "HUMAN_REVIEW_REQUIRED",
            "priority": "URGENT",
            "action": (
                "Activate the organization's approved human-support "
                "and emergency procedure immediately."
            ),
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    return {
        "escalation_required": False,
        "escalation_status": "NO_AUTOMATIC_ESCALATION",
        "priority": "NORMAL",
        "action": "Continue the standard support workflow.",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
