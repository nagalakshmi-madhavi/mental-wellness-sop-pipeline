# Mental Wellness Crisis Response SOP Pipeline

## Project Overview

The Mental Wellness Crisis Response SOP Pipeline is an educational Python-based project that demonstrates an AI-assisted workflow for processing mental wellness scenarios.

It validates incoming scenario data, identifies configured emotional distress indicators, retrieves relevant Standard Operating Procedures (SOPs), generates supportive responses, and creates human escalation records for HIGH-risk scenarios.

The project supports both a Mock AI Provider and a real LLM integration using the Groq API.

## Key Features

- **Input Validation:** Validates incoming scenario data using Pydantic.
- **Risk Assessment:** Identifies configured HIGH, MODERATE, and LOW risk indicators using keyword-based rules.
- **SOP Retrieval:** Retrieves relevant demonstration procedures using TF-IDF and cosine similarity.
- **Response Generation:** Generates predefined supportive responses.
- **AI Provider Architecture:** Supports Mock and Groq AI providers.
- **HIGH-Risk Safety Handling:** Skips external AI processing for HIGH-risk scenarios and creates an urgent human-review record.
- **Audit Logging:** Stores scenario IDs, risk levels, escalation statuses, and timestamps in JSON format.
- **Output Storage:** Saves pipeline results as JSON files.
- **Automated Testing:** Uses Pytest to verify agents, audit logging, and complete pipeline workflows.

## Technology Stack

- Python 3.13
- Pydantic
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Groq API
- Python-dotenv
- Pytest
- JSON

## Project Workflow

1. Load a sample scenario.
2. Validate the input using Pydantic.
3. Assess configured risk indicators.
4. Retrieve relevant demonstration SOPs.
5. Generate a predefined supportive response.
6. Select the configured AI provider (Mock or Groq).
7. Skip external AI processing for HIGH-risk scenarios.
8. Check escalation requirements.
9. Generate an audit record.
10. Save the final pipeline result as JSON.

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
│   ├── sample_01.json
│   ├── sample_02.json
│   ├── sample_03.json
│   └── sample_04.json
│
├── outputs/
├── ai_interaction_log/
│   └── audit_logger.py
│
├── tests/
│   ├── test_agents.py
│   ├── test_pipeline.py
│   └── test_audit_logger.py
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
git clone https://github.com/nagalakshmi-madhavi/mental-wellness-sop-pipeline.git
cd mental-wellness-sop-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the AI provider

Create a `.env` file in the project root.

For Groq integration:

```env
AI_PROVIDER=groq
GROQ_API_KEY=your_groq_api_key
```

For Mock provider:

```env
AI_PROVIDER=mock
```

Replace `your_groq_api_key` with your own Groq API key.

**Security:** Never upload your `.env` file or expose your API key in GitHub.

### 6. Run the project

```bash
python main.py
```

### 7. Run automated tests

```bash
python -m pytest -v
```

## Current Test Results

**11 automated tests passed successfully.**

The tests cover:

- Valid and invalid scenario inputs.
- HIGH and MODERATE risk identification.
- HIGH, MODERATE, and LOW escalation behavior.
- Audit log creation.
- Complete HIGH-risk pipeline execution.
- Complete LOW-risk pipeline execution.
- Complete MODERATE-risk pipeline execution.

## Limitations and Safety Disclaimer

This project is an educational demonstration, not a clinical assessment, diagnosis, treatment, or emergency-response service.

- Risk classification currently uses basic keyword matching and is not a validated clinical assessment.
- LOW or MODERATE classification does not establish that a person is safe.
- Demonstration SOPs are fictional and are not official clinical procedures.
- The escalation module creates a local record but does not automatically contact a human responder or emergency service.
- Groq-generated responses are not a replacement for trained human support.
- Real-world deployment requires qualified review, approved procedures, privacy safeguards, and monitored human intervention.

## Future Enhancements

- Improve risk identification beyond keyword-based rules.
- Implement secure and structured audit logging.
- Integrate a monitored human escalation workflow.
- Expand automated testing.
- Add additional sample scenarios and reporting capabilities.

## Author

Developed as an educational AI-assisted workflow project.
## 🚀 Live Demo

**MindCare AI – Mental Wellness Crisis Response SOP Pipeline**

Try the deployed application here:

🌐 [Open MindCare AI Live Application](https://mental-wellness-sop-pipeline-jamaqedqdsqnzsatinlgqn.streamlit.app/)

Deployed using Streamlit Community Cloud.