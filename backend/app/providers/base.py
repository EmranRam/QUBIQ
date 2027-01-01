from typing import Protocol


class ProviderError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


class TextProvider(Protocol):
    name: str

    async def generate(self, prompt: str) -> str: ...
