import httpx

from .base import ProviderError


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, api_key: str, model: str):
        self._key = api_key
        self._model = model

    async def generate(self, prompt: str) -> str:
        try:
            async with httpx.AsyncClient(timeout=60) as client:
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
            text = "".join(
                block["text"] for block in response.json()["content"] if block["type"] == "text"
            )
        except (httpx.HTTPError, KeyError, TypeError, ValueError) as error:
            raise ProviderError("provider_failed", "Text provider request failed.") from error
        if not text:
            raise ProviderError("provider_failed", "Text provider returned no text.")
        return text
