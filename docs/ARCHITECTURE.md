# QUBIQ — Architecture

## High-level view

```text
Web client (Next.js) ─────┐
                          ├── HTTPS / versioned API ── FastAPI backend
iOS client (Expo) ────────┤                              │
                          │                              ├── Auth & users
Android client (Expo) ────┘                              ├── Projects & assets
                                                         ├── AI orchestration
                                                         ├── Provider adapters
                                                         └── Jobs / usage
                                                               │
                                      PostgreSQL (planned) ────┤
                                      Object storage (planned) ┤
                                      Queue/workers (planned) ┘
```

## Technology choices

| Layer | Initial choice | Responsibility |
|---|---|---|
| Web | Next.js + TypeScript | Browser experience |
| Mobile | React Native + Expo | iOS and Android apps |
| API | Python + FastAPI | Shared business logic |
| Database | PostgreSQL (planned) | Persistent product data |
| Media | S3-compatible storage (planned) | Uploads and generated assets |
| Async jobs | Queue + workers (planned) | Long-running media tasks |

## Boundaries

- Clients own presentation and platform interactions, not provider secrets.
- Backend owns authentication, authorization, validation, quotas, task orchestration, and provider communication.
- Provider adapters hide vendor-specific request/response formats.
- Media binaries belong in object storage; database rows hold metadata and ownership.
- Long-running generation should use job IDs and status polling or server-sent events rather than holding a request open.

## Initial API conventions

- Base path: `/api/v1`.
- JSON for ordinary request/response data.
- Consistent error envelope with a machine-readable code and safe message.
- Validate all input at the API boundary.
- Health endpoint: `GET /health`.

## Important implementation note

This is the target architecture, not a claim that these services are already deployed. Database, storage, authentication, queue, and AI providers are future implementation steps.
