# QUBIQ Backend

Python + FastAPI service shared by Web, iOS, and Android.

## Local development

1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`.
3. From this directory run: `uvicorn app.main:app --reload`.
4. Check `http://127.0.0.1:8000/health`.

The current service only exposes health and API-root endpoints. Authentication, persistence, AI providers, and media processing are not implemented yet.
