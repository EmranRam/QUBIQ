# QUBIQ — AI Project Review Brief

> Purpose: give another AI assistant enough context to review the repository accurately, understand the product direction, and recommend the next engineering steps without mistaking the prototype for a finished product.

## 1. Repository and current Git state

- Repository: https://github.com/EmranRam/QUBIQ
- Default branch: `main`
- Current implementation branch: `codex/first-ai-workflow`
- Open draft pull request: https://github.com/EmranRam/QUBIQ/pull/1
- PR title: **Add first QUBIQ storyboard workflow**
- The implementation branch is based on commit `519a7ebdeed1b58572027de43fa420ec0831e22c`.
- The implementation commit reviewed so far: `72ff8495204c2accf0405a11075ae86e401ddad3`.
- The PR has not been merged into `main`. Do not assume the default branch contains the new workflow.
- GitHub Actions CI for the implementation commit completed successfully: backend tests, frontend lint, and frontend production build all passed. This does not prove that a real Anthropic request or full browser-to-backend deployment works.

Always inspect the live repository and PR before making claims about the current state; this brief can become outdated.

## 2. Product in one paragraph

QUBIQ is intended to become an international, modular AI creation ecosystem: one central assistant coordinates tasks, specialized tools create or transform text, images, video, voice, translations and other media, while a shared workspace preserves project context and assets. The product should feel like one coherent environment rather than a disconnected collection of AI tools. The long-term direction is broad and platform-independent, but development must proceed in small, verifiable increments.

Working brand promise: **“One ecosystem. Infinite possibilities.”**

## 3. Product direction already approved

The project owner has approved these high-level choices:

- Scope: broad AI ecosystem, not only a Shorts generator.
- Brand: QUBIQ.
- Platforms: Web, iOS and Android.
- Experience: unified assistant plus specialized modules.
- AI strategy: hybrid. Use external model providers initially; consider own models/components later where justified.
- Audience and ambition: international/public product, but only after security, privacy, reliability, safety, legal and cost-readiness work.
- General product priorities: quality, simplicity, accessibility and broad usefulness.

Planned module concepts:

1. **QUBIQ Writer** — writing, ideas, scripts and code.
2. **QUBIQ Image** — image generation and editing.
3. **QUBIQ Video** — video generation and scene creation.
4. **QUBIQ Voice** — speech, voice-over, transcription and subtitles.
5. **QUBIQ Studio** — organizing and editing creative assets.
6. **QUBIQ Translate** — translation and localization.
7. **QUBIQ Workspace** — projects, history, files and settings.

These are product concepts, not claims that these modules already exist.

## 4. What exists today

The repository contains an earlier browser-based Shorts Planner prototype and a newer application foundation.

### Existing root prototype — preserve it

- `index.html`
- `styles.css`
- `app.js`

This is an existing standalone Shorts Planner prototype. It has language, topic, style and duration controls and locally generated template-based output. It is not connected to a real AI model. It supports more languages than the first backend endpoint.

The implementation branch includes accessibility and replacement-safety improvements:
- style buttons update `aria-pressed`;
- style controls have an accessible group label;
- topic substitution uses a replacement callback so special replacement sequences in user text are not interpreted by JavaScript.

**Do not delete, overwrite, or casually redesign this prototype.** It is an existing project asset and should remain functional while the larger platform evolves.

### Frontend foundation

- `frontend/` — Next.js + TypeScript application.
- `frontend/app/page.tsx` — landing page and entry point for the storyboard form.
- `frontend/app/storyboard-form.tsx` — client-side form that submits a topic, language and duration.
- `frontend/app/globals.css` — base and form styling.
- `frontend/next.config.ts` — same-origin rewrite proxy to the FastAPI backend.
- `frontend/package.json` — scripts and dependencies.

### Backend foundation

- `backend/` — Python + FastAPI service.
- `backend/app/main.py` — health, API root and storyboard endpoint.
- `backend/app/providers/base.py` — provider protocol and provider error.
- `backend/app/providers/stub.py` — offline demo provider.
- `backend/app/providers/anthropic.py` — optional Anthropic Messages API adapter.
- `backend/app/providers/__init__.py` — provider selection from environment.
- `backend/tests/test_api.py` — initial API tests.
- `backend/.env.example` — configuration example; contains no secret.

### CI

- `.github/workflows/ci.yml` runs backend pytest, frontend lint and frontend build.
- At the reviewed commit CI passed all three checks.
- The repository did not yet contain `frontend/package-lock.json`; therefore CI uses `npm install`, not `npm ci`. Adding and committing a lockfile, then switching to `npm ci`, is a recommended reproducibility improvement.

## 5. First working vertical slice: storyboard endpoint

The current implementation branch adds:

- `POST /api/v1/storyboard`
- Request fields:
  - `topic`: required string, 1–240 characters after whitespace stripping.
  - `language`: English, Russian or Azerbaijani.
  - `duration`: 30, 45 or 60 seconds.
- A provider abstraction selected using `QUBIQ_TEXT_PROVIDER`.
- Default provider: `stub`. It is offline, does not call an AI model and does not incur model API cost. It returns a clearly labelled demo response containing the prompt.
- Optional provider: `anthropic`, configured with server-side `ANTHROPIC_API_KEY` and `QUBIQ_TEXT_MODEL`.
- Frontend form sends a same-origin request to `/api/v1/storyboard`; Next.js rewrites it to FastAPI using `QUBIQ_API_URL`.

The Anthropic integration is a minimal first adapter, not yet a production-grade provider integration. Real provider calls, timeouts, malformed responses, retries, token/cost accounting and provider-specific operational behavior need more tests.

## 6. Known limitations and risks

Do not describe QUBIQ as production-ready.

Not implemented or not yet verified:

- Authentication, user accounts and authorization.
- Rate limiting, quotas, abuse prevention and cost controls.
- Moderation and safety policies across generation workflows.
- Persistent database, project history and asset storage.
- Background jobs/queues for long-running media generation.
- Provider fallback, retries, observability and usage metering.
- Production deployment configuration and secrets management.
- Full end-to-end browser testing and live Anthropic verification.
- Native iOS/Android applications.
- Most planned modules.

Security note: do not expose an Anthropic-configured backend publicly until authentication, rate limits, quotas, abuse controls, safe secret handling and cost protections are implemented. Never put provider API keys in frontend code, repository files or client-side environment variables.

Privacy, copyright, consent, user safety, localization and reliability must be treated as product requirements, not afterthoughts.

## 7. Current technical direction

The intended architecture direction is:

- Web: Next.js + TypeScript.
- Mobile: React Native + Expo (planned; not yet implemented).
- API/backend: Python + FastAPI.
- Database: PostgreSQL later, when persistence is introduced.
- Object storage: S3-compatible storage later, when user assets are introduced.
- Long-running work: queues/workers later, for media tasks.
- AI Core: provider-neutral internal interfaces and server-side adapters.

Avoid introducing infrastructure prematurely. Recommend the smallest change that creates a real user-visible capability while keeping a path toward the approved architecture.

## 8. How the project owner wants to work

The project owner is a beginner in programming but learns quickly. They want to build the product step by step with an AI assistant, understand important decisions, and avoid unnecessary complexity. They may be working from a phone and may not have a desktop computer available.

When proposing work:
- Explain technical terms in plain language.
- Separate essential work from optional improvements.
- Prefer small, reviewable changes.
- Preserve existing working code and approved product decisions.
- Do not silently replace the architecture or rewrite large parts of the project.
- Do not invent credentials, services, completed features or test results.
- Ask before destructive changes, merging, deleting files, or exposing paid providers publicly.

## 9. Recommended review priorities

Please inspect the live repository and review the open PR. Then assess the project in this order:

1. **Repository integrity:** confirm the root Shorts Planner and existing documentation remain intact; identify what is on `main` versus the feature branch.
2. **Correctness:** review the API request/response contract, validation, provider selection, exception handling and frontend request lifecycle.
3. **Security and privacy:** identify concrete risks before any public deployment, especially secrets, costs, abuse, user input and provider responses.
4. **Testing:** assess current tests and propose high-value tests for validation, provider errors, timeouts, frontend behavior and integration.
5. **Architecture:** assess whether the current foundations can grow toward the approved ecosystem without overengineering.
6. **UX:** assess whether the first workflow communicates demo mode versus real AI clearly and is usable on mobile.
7. **Next milestone:** recommend a short, prioritized plan with acceptance criteria.

For every finding, label it as one of:
- **Blocker** — must fix before the relevant release.
- **Important** — should fix soon.
- **Later** — can wait.
- **Optional** — improvement, not a requirement.

For each proposed code change, identify exact files, explain why it is needed, state risks, and include a test/verification method. Do not edit the repository unless explicitly asked.

## 10. Important distinction

There are three different states:

- **Product vision:** the broad ecosystem described above.
- **Existing prototype:** the standalone Shorts Planner in the repository root.
- **Current implementation:** an early Next.js + FastAPI foundation and one storyboard vertical slice on an unmerged feature branch.

Keep these states separate in your analysis. The goal is to evolve the prototype into the larger QUBIQ ecosystem without losing working assets or pretending planned functionality already exists.
