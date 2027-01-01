class StubProvider:
    """Offline placeholder: no AI, no cost."""

    name = "stub"

    async def generate(self, prompt: str) -> str:
        topic = prompt.rsplit(":", 1)[-1].strip()
        return (
            "DEMO STORYBOARD — SAMPLE OUTPUT (no AI model was called)\n\n"
            f"Topic: {topic}\n\n"
            "Hook: Introduce the central idea with one surprising question.\n"
            "Setup: Give the viewer the essential context.\n"
            "Build: Develop the idea in two concise beats.\n"
            "Payoff: Reveal the key insight or memorable moment.\n"
            "Close: End with a clear final thought."
        )
