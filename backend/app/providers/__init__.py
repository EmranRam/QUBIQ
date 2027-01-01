import os

from .anthropic import AnthropicProvider
from .base import ProviderError, TextProvider
from .stub import StubProvider


def get_provider() -> TextProvider:
    name = os.getenv("QUBIQ_TEXT_PROVIDER", "stub")
    if name == "stub":
        return StubProvider()
    if name == "anthropic":
        key = os.getenv("ANTHROPIC_API_KEY")
        model = os.getenv("QUBIQ_TEXT_MODEL")
        if not key or not model:
            raise ProviderError("provider_not_configured", "Text provider is not configured.")
        return AnthropicProvider(key, model)
    raise ProviderError("provider_not_configured", "Unknown text provider.")
