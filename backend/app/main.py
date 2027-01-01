from fastapi import FastAPI

app = FastAPI(
    title="QUBIQ API",
    version="0.1.0",
    description="Shared API for QUBIQ web and mobile clients.",
)


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "qubiq-api"}


@app.get("/api/v1", tags=["system"])
async def api_root() -> dict[str, str]:
    return {"name": "QUBIQ API", "version": "v1"}
