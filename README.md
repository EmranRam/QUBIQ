# QUBIQ

**One ecosystem. Infinite possibilities.**

QUBIQ is a planned international AI ecosystem with one unified experience: a central assistant, specialist modules, and shared projects across Web, iOS, and Android.

## Product vision

QUBIQ aims to help users move from an idea to a finished outcome through connected AI workflows. Its differentiation is intended to come from workflow continuity, persistent project context, provider flexibility, global readiness, and transparent usage—not simply from collecting many tools in one interface.

See [Product Vision 1.0](docs/PRODUCT_VISION.md).

## Product modules

- **QUBIQ Writer** — ideas, writing, scripts, summaries, and code assistance.
- **QUBIQ Image** — image generation and editing.
- **QUBIQ Video** — video generation and scene workflows.
- **QUBIQ Voice** — speech, narration, transcription, and subtitles.
- **QUBIQ Studio** — arranging and editing project assets and preparing exports.
- **QUBIQ Translate** — translation, localization, and cultural adaptation.
- **QUBIQ Workspace** — projects, files, history, preferences, and collaboration foundations.

## Approved strategy

- **Interface:** unified central assistant plus specialist modules.
- **AI:** hybrid strategy—external providers first, with proprietary models/components considered later when justified.
- **Platforms:** Web, iOS, Android.
- **Launch:** public global release, after security, privacy, reliability, rights, support, and cost-readiness checks.

## Repository status

This repository has two layers:

1. **Legacy browser prototype (preserved):** `index.html`, `styles.css`, and `app.js`. The Shorts Planner uses local templates and does not call a real AI model.
2. **New platform foundation:** `frontend/`, `mobile/`, `backend/`, and `docs/`. These are starter scaffolds, not a production-ready service.

## Documentation

- [Product Vision 1.0](docs/PRODUCT_VISION.md)
- [Technical Specification](docs/TECHNICAL_SPEC.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)

## Target architecture

- Web: Next.js + TypeScript.
- Mobile: React Native + Expo for iOS and Android.
- Backend: Python + FastAPI, shared by all clients.
- Planned data: PostgreSQL.
- Planned media: S3-compatible object storage.
- Planned long-running tasks: queue and workers.
- AI: server-side provider-neutral adapters and routing.

## Legacy prototype

Open `index.html` in a browser. No build step or API key is required for this prototype.

## Security principles

- Never put provider API keys or secrets in browser or mobile client code.
- Keep provider credentials on the backend in environment variables or a secrets manager.
- Add authentication, authorization, rate limits, usage limits, and privacy controls before public release.
- Explain external provider processing and respect rights and consent for uploaded media, voices, and likenesses.

## License

License to be selected.
