from agents.validation_agent import validate_scenario
from agents.risk_assessment_agent import assess_risk
from agents.escalation_agent import handle_escalation


def test_valid_scenario():
    result = validate_scenario({
        "scenario_id": "TEST01",
        "message": "I feel stressed"
    })
    assert result["valid"] is True


def test_invalid_scenario():
    result = validate_scenario({
        "scenario_id": "TEST02",
        "message": ""
    })
    assert result["valid"] is False


def test_high_risk():
    result = assess_risk("I want to kill myself")
    assert result["risk_level"] == "HIGH"


def test_moderate_risk():
    result = assess_risk("I feel hopeless")
    assert result["risk_level"] == "MODERATE"


def test_high_risk_escalation():
    result = handle_escalation({"risk_level": "HIGH"})
    assert result["escalation_required"] is True
    assert result["priority"] == "URGENT"


def test_moderate_risk_escalation():
    result = handle_escalation({"risk_level": "MODERATE"})
    assert result["escalation_required"] is False
    assert result["valid"] is False


def test_high_risk():
    result = assess_risk("I want to kill myself")

    assert result["risk_level"] == "HIGH"


def test_moderate_risk():
    result = assess_risk("I feel hopeless")

    assert result["risk_level"] == "MODERATE"


def test_high_risk_escalation():
    result = handle_escalation({
        "risk_level": "HIGH"
    })

    assert result["escalation_required"] is True
    assert result["priority"] == "URGENT"


def test_moderate_risk_escalation():
    result = handle_escalation({
        "risk_level": "MODERATE"
    })

    assert result["escalation_required"] is False