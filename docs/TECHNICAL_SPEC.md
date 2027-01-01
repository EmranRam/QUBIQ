# QUBIQ — Technical Specification

**Status:** approved product direction; implementation foundation  
**Brand:** QUBIQ  
**Platforms:** Web, iOS, Android  
**Audience:** global / broad audience  
**Product vision:** [Product Vision 1.0](PRODUCT_VISION.md)

## 1. Product overview

QUBIQ is a unified AI ecosystem. Its primary experience combines a central conversational assistant with specialist modules. The assistant helps users plan workflows, route tasks to modules, and maintain context across a project.

The same account, projects, assets, settings, and workflow state should be available across Web, iOS, and Android through a shared, versioned backend API.

## 2. Approved product decisions

- **Direction:** ecosystem.
- **Interface:** unified assistant plus directly accessible specialist modules.
- **AI strategy:** hybrid. Integrate external providers behind provider-neutral adapters first; consider proprietary models/components later when supported by product, quality, and economic evidence.
- **Launch ambition:** public and international. Public release is gated by security, privacy, reliability, rights, support, and cost readiness.
- **Main advantage:** a connected workflow balancing output quality, ease of use, affordability, and global accessibility.

## 3. Product modules

1. **QUBIQ Writer:** ideas, scripts, text, summaries, and code assistance.
2. **QUBIQ Image:** image generation and editing.
3. **QUBIQ Video:** video generation and scene workflows.
4. **QUBIQ Voice:** speech, narration, transcription, and subtitles.
5. **QUBIQ Studio:** asset arrangement, editing, and exports.
6. **QUBIQ Translate:** translation, localization, and cultural adaptation.
7. **QUBIQ Workspace:** accounts, projects, asset library, history, preferences, and collaboration foundations.

Modules are product boundaries. They do not imply that every capability is available in the first release.

## 4. Unified user experience

- The home experience provides a central assistant input and recent projects.
- Users can open any available specialist module directly.
- The assistant can propose a workflow and request user confirmation before costly or consequential operations.
- Outputs are attached to projects and represented as reusable assets.
- Changes to upstream assets may identify downstream outputs that could become outdated; automatic regeneration must not happen without clear user control.
- Loading, progress, retry, cancellation, failure, and usage/cost states must be understandable.

## 5. Platforms and clients

### Web
- Next.js and TypeScript.
- Responsive layouts for desktop, tablet, and mobile browsers.
- Accessible navigation, forms, and status/error states.

### iOS and Android
- React Native with Expo as the initial shared mobile approach.
- Shared design system and API contracts with Web.
- Platform-specific behavior for permissions, media selection, notifications, and sharing.

### Shared requirements
- Consistent identity, project model, and settings.
- API versioning and backward-compatible changes where practical.
- Clear handling of offline, slow-network, and failed-task states.

## 6. Backend and data architecture

- Python + FastAPI for the HTTP API.
- PostgreSQL planned for users, projects, assets metadata, jobs, and usage records.
- S3-compatible object storage planned for uploaded and generated media.
- Background workers/queue planned for long-running image, audio, and video tasks.
- Provider adapters isolate vendor-specific AI APIs from product logic.
- A usage and cost ledger is required before enabling paid generation.
- Authentication, authorization, quotas, and audit events belong on the server.

The initial repository scaffold does not yet include a production database, storage, queue, authentication, or AI provider connections.

## 7. AI Core and hybrid provider strategy

### Initial approach
- Integrate external AI providers through server-side adapters.
- Define provider-neutral task contracts for text, image, video, audio, transcription, and translation as needed.
- Keep provider credentials exclusively on the backend in environment variables or a managed secrets store.
- Store provider, model, task status, timestamps, safe error codes, and usage metadata for each job.
- Support timeouts, retries only when safe, cancellation where supported, and clear failure handling.
- Allow routing policies to consider quality, latency, availability, policy, and estimated cost.

### Longer-term proprietary capability
- Evaluate proprietary models, fine-tuned models, or specialized components only when measurable benefits justify the cost and operational burden.
- Do not train or deploy a foundation model as a prerequisite for the first release.
- Preserve the ability to replace providers without rewriting clients or project data.

## 8. Security, privacy, safety, and rights

- Never ship private API keys in frontend or mobile bundles.
- Add authentication, authorization, input validation, rate limiting, abuse prevention, and audit logging before public release.
- Minimize personal data and define retention, export, and deletion behavior.
- Obtain appropriate rights and permissions for uploaded assets, voices, and likenesses.
- Apply safety checks to prompts and generated content.
- Explain when external providers process user content and what data is sent.
- Publish clear terms, privacy information, and content/IP guidance before public release.

## 9. Quality requirements

- Mobile-first responsive behavior.
- Accessible semantic UI and keyboard navigation on Web.
- Typed API contracts and input validation.
- Automated tests for critical flows.
- Structured server logs without secrets or unnecessary personal data.
- Documented setup, deployment, monitoring, backup, and recovery procedures.
- Measure provider latency, failure rates, and cost per completed workflow.

## 10. First release scope

The first implementation milestone is a usable foundation, not the complete AI suite:
- unified application shell and navigation;
- central assistant interface with clearly labelled unavailable/placeholder capabilities until connected;
- module entry points;
- project/workspace foundation;
- FastAPI health endpoint and versioned API conventions;
- web and mobile starter clients;
- environment configuration examples with no real secrets.

The existing Shorts Planner remains available as a separate legacy prototype until a deliberate migration is approved.

## 11. Acceptance criteria for the foundation

- Existing root prototype files remain present and unchanged.
- Web, mobile, and backend have separate, understandable entry points.
- Backend exposes a health endpoint.
- No real credentials are committed.
- Product vision, architecture, and roadmap are documented.
- A new contributor can identify how each app is intended to run.
