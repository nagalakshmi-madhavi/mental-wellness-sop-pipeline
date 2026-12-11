from providers.base_provider import BaseProvider


class MockProvider(BaseProvider):

    def generate_response(self, prompt: str) -> str:

        return (
            "This is a demonstration response generated "
            "by the Mock AI Provider. "
            "Please follow the organization's approved "
            "support procedures."
        )