# Mental Wellness Crisis Response SOP Pipeline

## Project Overview

The Mental Wellness Crisis Response SOP Pipeline is an educational Python-based project designed to demonstrate how AI-assisted workflows can validate user inputs, identify configured emotional distress indicators, retrieve relevant Standard Operating Procedures (SOPs), generate supportive responses, and create human escalation records.

## Key Features

- **Input Validation:** Validates incoming scenario data using Pydantic.
- **Risk Assessment:** Identifies configured HIGH, MODERATE, and LOW risk indicators using keyword-based rules.
- **SOP Retrieval:** Retrieves relevant demonstration procedures using TF-IDF and cosine similarity.
- **Response Generation:** Generates supportive demonstration responses.
- **AI Provider Architecture:** Supports a Mock Provider and a placeholder for future real LLM integration.
- **Human Escalation:** Creates urgent escalation records for HIGH-risk scenarios.
- **Output Storage:** Saves pipeline results as JSON files.
- **Automated Testing:** Uses Pytest to verify important agent functions.

## Technology Stack

- Python 3.13
- Pydantic
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Python-dotenv
- Pytest
- JSON

## Project Workflow

1. Load a sample scenario.
2. Validate the input.
3. Assess configured risk indicators.
4. Retrieve relevant SOP documents.
5. Generate a supportive response.
6. Generate a demonstration provider response.
7. Check escalation requirements.
8. Combine the results.
9. Save the final output as JSON.

## Project Structure

```text
mental-wellness-sop-pipeline/
│
├── agents/
│   ├── validation_agent.py
│   ├── risk_assessment_agent.py
│   ├── sop_retrieval_agent.py
│   ├── response_agent.py
│   └── escalation_agent.py
│
├── providers/
│   ├── base_provider.py
│   ├── mock_provider.py
│   └── real_llm_provider.py
│
├── knowledge_base/
│   └── demo_sop.txt
│
├── retrieval/
│   └── sop_retriever.py
│
├── scenarios/
│   └── sample_01.json
│
├── outputs/
├── ai_interaction_log/
├── tests/
│   └── test_agents.py
│
├── main.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd mental-wellness-sop-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the project

```bash
python main.py
```

### 6. Run automated tests

```bash
python -m pytest -v
```

## Current Test Results

Six automated tests have passed successfully, covering:

- Valid and invalid scenario inputs.
- HIGH and MODERATE risk keyword detection.
- HIGH and MODERATE escalation behavior.

## Limitations and Safety Disclaimer

This project is an educational demonstration, not a clinical assessment, diagnosis, treatment, or emergency-response service.

- Risk classification currently uses basic keyword matching.
- Demonstration SOPs are fictional and are not official clinical procedures.
- The current escalation module creates a record but does not contact a human responder.
- The real LLM provider is currently a placeholder and is not connected to Groq.
- Real-world use requires qualified review, approved procedures, privacy safeguards, and monitored human intervention.

## Future Enhancements

- Integrate a real LLM provider.
- Improve risk identification and input validation.
- Implement secure audit logging.
- Connect a monitored human escalation workflow.
- Add more automated tests and sample scenarios.

## Author

Developed as an educational AI-assisted workflow project.
