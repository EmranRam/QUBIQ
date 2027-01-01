# QUBIQ Backend

Python + FastAPI service shared by Web, iOS, and Android.

## Local development

1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`.
3. From this directory run: `uvicorn app.main:app --reload`.
4. Check `http://127.0.0.1:8000/health`.

Endpoints: `/health`, `/api/v1`, `POST /api/v1/storyboard`. The default provider is an offline stub. There is no authentication or rate limiting yet, so do not expose this service publicly with a real API key.

Tests: `pip install -r requirements-dev.txt && pytest`. Configuration: see `.env.example`.
