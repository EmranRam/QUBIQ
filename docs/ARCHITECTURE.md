# QUBIQ — Architecture

## 1. Architectural goal

Support a unified AI ecosystem: one central assistant, specialist modules, shared projects, and consistent workflows across Web, iOS, and Android. Keep AI providers replaceable and keep secrets and orchestration on the backend.

## 2. High-level view

```text
Web (Next.js) ─────────────┐
iOS (React Native/Expo) ───┼── HTTPS / versioned API ── FastAPI backend
Android (React Native) ────┘                              │
                                                         ├── Auth & users
                                                         ├── Workspace / projects
                                                         ├── Unified assistant API
                                                         ├── Workflow orchestration
                                                         ├── Module services
                                                         ├── Provider adapters
                                                         ├── Usage / cost ledger
                                                         └── Async jobs
                                                               │
                                      PostgreSQL (planned) ────┤
                                      Object storage (planned) ┤
                                      Queue / workers (planned)┘
                                                               │
                                              External AI providers
                                              Proprietary models/components
                                              (future, selectively evaluated)
```

## 3. Technology choices

| Layer | Initial choice | Responsibility |
|---|---|---|
| Web | Next.js + TypeScript | Browser experience |
| Mobile | React Native + Expo | iOS and Android apps |
| API | Python + FastAPI | Shared business logic |
| Database | PostgreSQL (planned) | Persistent product data |
| Media | S3-compatible storage (planned) | Uploads and generated assets |
| Async jobs | Queue + workers (planned) | Long-running media tasks |
| AI integration | Provider-neutral adapters | External and future proprietary models |

## 4. Unified application experience

The client presents a central assistant as the primary entry point and specialist modules as direct destinations. Both use the same project context and asset model.

The assistant should:
1. interpret the user's goal;
2. identify the required capabilities;
3. propose or construct a workflow;
4. request confirmation before costly or consequential steps;
5. dispatch tasks through backend services;
6. present results and attach them to the project;
7. identify dependent outputs when source assets change.

The assistant must not silently spend credits, publish content, or trigger other consequential actions.

## 5. Backend boundaries

- Clients own presentation and platform interactions, not provider secrets.
- Backend owns authentication, authorization, validation, quotas, orchestration, provider communication, and usage accounting.
- Module services express product capabilities independently of vendor APIs.
- Provider adapters translate internal task contracts to vendor-specific APIs.
- Media binaries belong in object storage; database rows hold metadata and ownership.
- Long-running generation uses job IDs and status polling or server-sent events rather than holding a request open.

## 6. Hybrid AI provider architecture

### Provider adapter contract

Each adapter should expose a consistent internal interface for:
- capability discovery;
- request validation and normalization;
- task submission;
- task status/result retrieval;
- safe cancellation where supported;
- usage and cost metadata;
- normalized errors.

### Routing policy

A routing layer may choose among available providers using capability fit, quality, latency, availability, policy constraints, and estimated cost. Routing decisions should be observable and testable. Provider fallback must respect task semantics and user settings.

### Proprietary capabilities

External providers are the initial source of model capabilities. Proprietary models or specialized components may be evaluated later where they create measurable quality, cost, privacy, or control benefits. This is a strategic option, not a current implementation.

## 7. Core data concepts

Planned entities:
- User and account.
- Project and project membership.
- Asset and asset version.
- Workflow and workflow step.
- AI job and provider execution.
- Usage event and cost record.
- User preference and locale.

Project assets should retain provenance metadata where appropriate, including originating task/provider, timestamps, relationships, and user edits.

## 8. Initial API conventions

- Base path: `/api/v1`.
- JSON for ordinary request/response data.
- Consistent error envelope with a machine-readable code and safe message.
- Validate all input at the API boundary.
- Health endpoint: `GET /health`.
- Long-running work returns a job identifier and a queryable status.

## 9. Security and trust boundaries

- Provider credentials are server-only.
- Validate ownership and authorization for every project and asset operation.
- Apply rate limits, quotas, abuse controls, and audit events.
- Avoid logging secrets or unnecessary personal data.
- Define provider data-sharing disclosures, retention, export, and deletion behavior.
- Require rights/consent checks for relevant uploaded media, voices, and likenesses.
- Apply safety controls before and after generation where appropriate.

## 10. Operational qualities

- Instrument latency, provider failures, task completion, and cost.
- Use bounded retries with idempotency where possible.
- Make task states explicit: queued, running, succeeded, failed, cancelled.
- Design for provider outages and graceful degradation.
- Back up persistent data and document recovery.
- Test critical workflows across browser and mobile clients.

## 11. Current implementation status

This document describes the target architecture. The repository currently contains an early static Shorts Planner prototype and starter scaffolding. Database, storage, authentication, queue, provider adapters, orchestration, and mobile production features are not yet deployed.
