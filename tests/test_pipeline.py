import main
import json
from pathlib import Path

from agents.validation_agent import validate_scenario
from agents.risk_assessment_agent import assess_risk
from agents.response_agent import generate_response
from agents.escalation_agent import handle_escalation
from retrieval.sop_retriever import SOPRetriever


def test_complete_high_risk_pipeline():

    # Step 1: Load HIGH-risk scenario
    scenario_path = Path("scenarios/sample_02.json")

    with open(scenario_path, "r", encoding="utf-8") as file:
        scenario_data = json.load(file)

    # Step 2: Validate input
    validation = validate_scenario(scenario_data)
    assert validation["valid"] is True

    scenario = validation["scenario"]

    # Step 3: Assess risk
    risk_result = assess_risk(scenario["message"])
    assert risk_result["risk_level"] == "HIGH"

    # Step 4: Retrieve relevant SOPs
    retriever = SOPRetriever()
    sop_results = retriever.retrieve(scenario["message"])
    assert len(sop_results) > 0

    # Step 5: Generate support response
    response_result = generate_response(
        risk_result,
        sop_results
    )
    assert response_result["risk_level"] == "HIGH"

    # Step 6: Handle escalation
    escalation_result = handle_escalation(risk_result)

    assert escalation_result["escalation_required"] is True
    assert escalation_result["priority"] == "URGENT"


def test_complete_low_risk_pipeline():

    # Step 1: Load LOW-risk scenario
    scenario_path = Path("scenarios/sample_03.json")

    with open(scenario_path, "r", encoding="utf-8") as file:
        scenario_data = json.load(file)

    # Step 2: Validate input
    validation = validate_scenario(scenario_data)
    assert validation["valid"] is True

    scenario = validation["scenario"]

    # Step 3: Assess risk
    risk_result = assess_risk(scenario["message"])
    assert risk_result["risk_level"] == "LOW"

    # Step 4: Retrieve relevant SOPs
    retriever = SOPRetriever()
    sop_results = retriever.retrieve(scenario["message"])

    # Step 5: Generate support response
    response_result = generate_response(
        risk_result,
        sop_results
    )
    assert response_result["risk_level"] == "LOW"

    # Step 6: Handle escalation
    escalation_result = handle_escalation(risk_result)

    assert escalation_result["escalation_required"] is False
    assert escalation_result["priority"] == "NORMAL"


def test_complete_moderate_risk_pipeline():

    # Step 1: Load MODERATE-risk scenario
    scenario_path = Path("scenarios/sample_04.json")

    with open(scenario_path, "r", encoding="utf-8") as file:
        scenario_data = json.load(file)

    # Step 2: Validate input
    validation = validate_scenario(scenario_data)
    assert validation["valid"] is True

    scenario = validation["scenario"]

    # Step 3: Assess risk
    risk_result = assess_risk(scenario["message"])
    assert risk_result["risk_level"] == "MODERATE"

    # Step 4: Retrieve relevant SOPs
    retriever = SOPRetriever()
    sop_results = retriever.retrieve(scenario["message"])

    assert len(sop_results) > 0

    # Step 5: Generate support response
    response_result = generate_response(
        risk_result,
        sop_results
    )
    assert response_result["risk_level"] == "MODERATE"

    # Step 6: Handle escalation
    escalation_result = handle_escalation(risk_result)

    assert escalation_result["escalation_required"] is False
    assert escalation_result["priority"] == "NORMAL"

def test_high_risk_skips_groq_provider(monkeypatch):
    
    # Configure Groq as the selected provider
    monkeypatch.setattr(main, "AI_PROVIDER", "groq")

    # Fail the test if Groq provider is initialized
    def fail_if_groq_is_initialized():
        raise AssertionError(
            "Groq must not be initialized for HIGH-risk scenarios."
        )

    monkeypatch.setattr(
        main,
        "RealLLMProvider",
        fail_if_groq_is_initialized
    )

    # Run the HIGH-risk pipeline
    main.run_pipeline(Path("scenarios/sample_02.json"))
