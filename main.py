
import json
from pathlib import Path

from config import AI_PROVIDER

from agents.validation_agent import validate_scenario
from agents.risk_assessment_agent import assess_risk
from agents.response_agent import generate_response
from agents.escalation_agent import handle_escalation

from retrieval.sop_retriever import SOPRetriever

from providers.mock_provider import MockProvider
from providers.real_llm_provider import RealLLMProvider

from ai_interaction_log.audit_logger import save_audit_log


def run_pipeline(
    scenario_path=Path("scenarios/sample_03.json"),
    scenario_data=None
):

    # Step 1: Load scenario
    if scenario_data is None:
        with open(scenario_path, "r", encoding="utf-8") as file:
            scenario_data = json.load(file)

    # Step 2: Validate input
    validation = validate_scenario(scenario_data)

    if not validation["valid"]:
        return {
            "error": validation["error"]
        }

    scenario = validation["scenario"]

    # Step 3: Assess risk
    risk_result = assess_risk(scenario["message"])

    # Step 4: Retrieve relevant SOPs
    retriever = SOPRetriever()
    sop_results = retriever.retrieve(scenario["message"])

    # Step 5: Generate predefined support response
    response_result = generate_response(
        risk_result,
        sop_results
    )

    # Step 6: Select AI provider safely
    if risk_result["risk_level"] == "HIGH":

        ai_response = (
            "External AI processing skipped for HIGH-risk scenarios. "
            "Follow the approved human-support and emergency procedure."
        )

    elif AI_PROVIDER == "groq":

        provider = RealLLMProvider()
        ai_response = provider.generate_response(
            scenario["message"]
        )

    elif AI_PROVIDER == "mock":

        provider = MockProvider()
        ai_response = provider.generate_response(
            scenario["message"]
        )

    else:
        raise ValueError(
            f"Unsupported AI provider: {AI_PROVIDER}"
        )

    # Step 7: Handle escalation
    escalation_result = handle_escalation(risk_result)

    # Step 8: Save audit log
    audit_record = save_audit_log(
        scenario["scenario_id"],
        risk_result["risk_level"],
        escalation_result["escalation_status"]
    )

    # Step 9: Combine results
    final_result = {
        "scenario": scenario,
        "risk_assessment": risk_result,
        "retrieved_sops": sop_results,
        "support_response": response_result,
        "provider_response": ai_response,
        "escalation": escalation_result,
        "audit_record": audit_record
    }

    # Step 10: Save results
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / f"result_{scenario['scenario_id']}.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(final_result, file, indent=4)

    # Step 11: Display results
    print(json.dumps(final_result, indent=4))
    print(f"\nResults saved to: {output_file}")

    # Step 12: Return results to the webpage
    return final_result


if __name__ == "__main__":
    run_pipeline()


