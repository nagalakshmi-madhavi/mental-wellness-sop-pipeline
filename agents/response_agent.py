
def generate_response(risk_result, sop_results):

    risk_level = risk_result["risk_level"]

    if risk_level == "HIGH":
        message = (
            "Your safety is important. "
            "Please connect with a trained human support person immediately. "
            "The automated system cannot provide emergency assistance."
        )

    elif risk_level == "MODERATE":
        message = (
            "It sounds like you may be experiencing emotional distress. "
            "You deserve support. Consider speaking with someone you trust "
            "or a qualified mental health professional."
        )

    else:
        message = (
            "Thank you for sharing. "
            "If you need support, consider speaking with someone you trust."
        )

    return {
        "risk_level": risk_level,
        "response": message,
        "sop_references": [
            result["content"].splitlines()[0]
            for result in sop_results
        ],
        "disclaimer": (
            "This is an educational demonstration, not a diagnostic "
            "or emergency service."
        )
    }
