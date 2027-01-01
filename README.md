# QUBIQ

QUBIQ is a planned multi-platform AI creation workspace for a global audience.

## Product direction

One product across **Web, iOS, and Android**, powered by a shared backend and API.

Planned modules:
- **QUBIQ Writer** — ideas, scripts, articles, and text.
- **QUBIQ Image** — image generation and visual assets.
- **QUBIQ Video** — video generation from prompts, images, and scripts.
- **QUBIQ Voice** — speech, narration, and subtitles.
- **QUBIQ Studio** — assembling scenes, audio, captions, and exports.
- **QUBIQ Translate** — translation and cultural adaptation.
- **QUBIQ Workspace** — projects, history, settings, and exports.

## Repository status

This repository currently contains two layers:

1. **Legacy browser prototype (kept intact):** `index.html`, `styles.css`, and `app.js`. The Shorts Planner uses local templates; it does not call an AI model.
2. **New platform foundation:** `frontend/`, `mobile/`, `backend/`, and `docs/`. These are starter scaffolds, not a production-ready service.

## Architecture

- Web: Next.js + TypeScript.
- Mobile: React Native + Expo (iOS and Android).
- Backend: Python + FastAPI, shared by all clients.
- Planned data layer: PostgreSQL.
- Planned media storage: S3-compatible object storage.
- Planned background processing: a queue/worker system when long-running media tasks are introduced.

See [Technical Specification](docs/TECHNICAL_SPEC.md), [Architecture](docs/ARCHITECTURE.md), and [Roadmap](docs/ROADMAP.md).

## Getting started

The legacy prototype can be opened directly in a browser:

- Open `index.html`.
- No build step or API key is required.

The new frontend and backend are starter projects and require their respective development tools to run locally. Setup instructions will be expanded as implementation progresses.

## Security principles

- Never put provider API keys or other secrets in browser or mobile client code.
- Keep provider credentials on the backend in environment variables or a secrets manager.
- Add authentication, rate limits, usage limits, and privacy controls before public launch.
- Integrate AI providers behind server-side adapters so providers can be changed without rewriting the clients.

## License

License to be selected.
