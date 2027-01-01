class StubProvider:
    """Offline placeholder: no AI, no cost."""

    name = "stub"

    async def generate(self, prompt: str) -> str:
        return "Demo response (no AI model connected).\n\n" + prompt
