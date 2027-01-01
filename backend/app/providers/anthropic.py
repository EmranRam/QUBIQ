import httpx

from .base import ProviderError


def extract_message_text(payload: dict) -> str:
    """Return complete text only when Anthropic reports a completed response."""
    if payload.get("stop_reason") not in {"end_turn", "stop_sequence"}:
        raise ProviderError(
            "provider_incomplete",
            "Text provider did not complete the response.",
        )
    content = payload.get("content")
    if not isinstance(content, list):
        raise ProviderError("provider_failed", "Text provider returned an invalid response.")
    text = "".join(
        block["text"]
        for block in content
        if isinstance(block, dict)
        and block.get("type") == "text"
        and isinstance(block.get("text"), str)
    )
    if not text:
        raise ProviderError("provider_failed", "Text provider returned no text.")
    return text


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, api_key: str, model: str):
        self._key = api_key
        self._model = model

    async def generate(self, prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=25) as client:
                response = await client.post(
                    "https://api.anthropic.com/v1/messages",
                    headers={"x-api-key": self._key, "anthropic-version": "2023-06-01"},
                    json={
                        "model": self._model,
                        "max_tokens": 1000,
                        "messages": [{"role": "user", "content": prompt}],
                    },
                )
            response.raise_for_status()
            return extract_message_text(response.json())
        except ProviderError:
            raise
        except (httpx.HTTPError, KeyError, TypeError, ValueError) as error:
            raise ProviderError("provider_failed", "Text provider request failed.") from error
