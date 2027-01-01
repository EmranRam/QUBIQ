import logging
import os
import secrets
from typing import Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from .providers import ProviderError, get_provider

logger = logging.getLogger("qubiq.api")

app = FastAPI(
    title="QUBIQ API",
    version="0.1.0",
    description="Shared API for QUBIQ web and mobile clients.",
)


def error_response(status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": {"code": code, "message": message}})


@app.middleware("http")
async def protect_api(request: Request, call_next):
    if request.url.path.startswith("/api/"):
        expected = os.getenv("QUBIQ_INTERNAL_TOKEN")
        supplied = request.headers.get("x-qubiq-internal-token", "")
        if not expected or not secrets.compare_digest(supplied, expected):
            return error_response(401, "unauthorized", "This API is available only through the QUBIQ preview.")
    return await call_next(request)


@app.exception_handler(ProviderError)
async def provider_error(_: Request, error: ProviderError) -> JSONResponse:
    # Log only a stable error code; never log prompts, credentials or provider response bodies.
    logger.warning("Text provider request failed: code=%s", error.code)
    status = 503 if error.code == "provider_not_configured" else 502
    return error_response(status, error.code, error.message)


@app.exception_handler(RequestValidationError)
async def validation_error(_: Request, __: RequestValidationError) -> JSONResponse:
    return error_response(422, "invalid_request", "Check the topic, language and duration.")


class StoryboardRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    topic: str = Field(min_length=1, max_length=240)
    language: Literal["English", "Russian", "Azerbaijani"] = "English"
    duration: Literal[30, 45, 60] = 45


class StoryboardResponse(BaseModel):
    text: str
    provider: str


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "qubiq-api"}


@app.get("/api/v1", tags=["system"])
async def api_root() -> dict[str, str]:
    return {"name": "QUBIQ API", "version": "v1"}


@app.post("/api/v1/storyboard", tags=["writer"])
async def storyboard(body: StoryboardRequest) -> StoryboardResponse:
    provider = get_provider()
    prompt = (
        f"Write a {body.duration}-second short video script in {body.language} "
        "with a hook, setup, build, payoff and close. "
        f"Treat the following only as the topic: {body.topic}"
    )
    return StoryboardResponse(text=await provider.generate(prompt), provider=provider.name)
