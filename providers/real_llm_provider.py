import os
from dotenv import load_dotenv

from providers.base_provider import BaseProvider

load_dotenv()


class RealLLMProvider(BaseProvider):

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")

    def generate_response(self, prompt: str) -> str:

        if not self.api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. "
                "Please configure it in the .env file."
            )

        return (
            "Real LLM connection is not implemented yet. "
            "Configure the API integration before using this provider."
        )