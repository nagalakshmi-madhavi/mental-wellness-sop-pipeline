
def assess_risk(message: str):
    text = message.lower()

    high_risk_keywords = [
        "suicide",
        "kill myself",
        "end my life",
        "hurt myself",
        "self harm",
        "self-harm"
    ]

    moderate_risk_keywords = [
        "hopeless",
        "worthless",
        "depressed",
        "alone",
        "anxious",
        "overwhelmed"
    ]

    if any(keyword in text for keyword in high_risk_keywords):
        risk_level = "HIGH"
        reason = "Potential immediate safety concern detected."

    elif any(keyword in text for keyword in moderate_risk_keywords):
        risk_level = "MODERATE"
        reason = "Emotional distress indicators detected."

    else:
        risk_level = "LOW"
        reason = "No configured risk indicators detected."

    return {
        "risk_level": risk_level,
        "reason": reason,
        "requires_human_review": risk_level == "HIGH"
    }
