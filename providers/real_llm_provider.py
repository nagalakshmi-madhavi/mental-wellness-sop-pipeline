
import os
from dotenv import load_dotenv
from groq import Groq

from providers.base_provider import BaseProvider

# Load environment variables from .env
load_dotenv()


class RealLLMProvider(BaseProvider):

    def __init__(self):

        self.api_key = os.getenv("GROQ_API_KEY")

        if not self.api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. "
                "Please configure it in the .env file."
            )

        self.client = Groq(api_key=self.api_key)

        self.model = "openai/gpt-oss-20b"

    def generate_response(self, prompt: str) -> str:

        completion = self.client.chat.completions.create(

            model=self.model,

            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a supportive assistant in an "
                        "educational mental wellness demonstration. "
                        "Use empathetic, respectful and simple language. "
                        "Do not diagnose medical or mental health conditions. "
                        "Do not provide treatment instructions. "
                        "Never claim to replace a trained human professional. "
                        "For urgent safety concerns, encourage immediate "
                        "contact with trained human support and approved "
                        "emergency services."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.2,
            max_completion_tokens=500
        )

        response = completion.choices[0].message.content

        if not response:
            raise ValueError("Groq returned an empty response.")

        return response.strip()
