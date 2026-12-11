
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Project folders
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"
SCENARIOS_DIR = BASE_DIR / "scenarios"
OUTPUTS_DIR = BASE_DIR / "outputs"
LOGS_DIR = BASE_DIR / "ai_interaction_log"

# Application settings
APP_NAME = "Mental Wellness Crisis Response SOP Pipeline"
APP_VERSION = "1.0.0"

# AI provider settings
import os
from dotenv import load_dotenv

load_dotenv()

AI_PROVIDER = os.getenv("AI_PROVIDER", "mock").lower()

# Retrieval settings
TOP_K_RESULTS = 3

# Safety settings
ENABLE_HUMAN_ESCALATION = True
