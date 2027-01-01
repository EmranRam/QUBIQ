# QUBIQ — Technical Specification

**Status:** approved product direction; initial foundation  
**Brand:** QUBIQ  
**Platforms:** Web, iOS, Android  
**Audience:** global / general audience

## 1. Product overview

QUBIQ is intended to become a multi-platform AI creation workspace. It will bring text, image, video, voice, editing, translation, and project management into one coherent product.

The product must share accounts, projects, settings, and core workflows across Web, iOS, and Android. The clients will communicate with one backend through a versioned API.

## 2. Product modules

1. **QUBIQ Writer:** generate and revise ideas, scripts, captions, and longer text.
2. **QUBIQ Image:** create and refine images and other visual assets.
3. **QUBIQ Video:** create video from text prompts, images, and scripts.
4. **QUBIQ Voice:** narration, speech generation, subtitles, and voice-related workflows.
5. **QUBIQ Studio:** arrange generated assets, scenes, audio, and captions; prepare exports.
6. **QUBIQ Translate:** translate and adapt content for language and cultural context.
7. **QUBIQ Workspace:** accounts, projects, asset library, history, preferences, and exports.

Modules are product boundaries. They do not imply that every capability is available in the first release.

## 3. Platforms and clients

### Web
- Next.js and TypeScript.
- Responsive layouts for desktop, tablet, and mobile browsers.
- Accessible forms, navigation, loading, empty, and error states.

### iOS and Android
- React Native with Expo as the initial shared mobile approach.
- Shared design language and API contracts with Web.
- Platform-specific behavior where required (permissions, media picker, notifications, sharing).

### Shared requirements
- Consistent identity, project model, and user settings.
- API versioning and backward-compatible changes where practical.
- Clear handling of offline, slow-network, and failed-task states.

## 4. Backend and data architecture

- Python + FastAPI for HTTP API.
- PostgreSQL planned for users, projects, jobs, and metadata.
- S3-compatible object storage planned for generated and uploaded media.
- Background workers/queue planned for long-running image, audio, and video tasks.
- Provider adapters isolate vendor-specific AI APIs from product logic.
- A usage and cost ledger should be designed before enabling paid generation.

The initial repository scaffold does not yet include production database, storage, queue, or AI provider connections.

## 5. AI provider integration

- All provider calls must be server-side.
- Use a provider-neutral internal interface for text, image, video, and audio tasks.
- Track task status, provider, timestamps, errors, and estimated/actual usage.
- Support timeouts, retries where safe, and clear user-facing failure messages.
- Do not promise a feature until a provider, rights, safety, and cost review is complete.

## 6. Security, privacy, and trust

- Never ship private API keys in frontend or mobile bundles.
- Use environment variables or a managed secrets store on the server.
- Add authentication, authorization, input validation, rate limiting, abuse prevention, and audit logging before public launch.
- Minimize personal data; define retention and deletion behavior.
- Obtain appropriate rights and permissions for uploaded assets, voices, and likenesses.
- Apply safety checks to prompts and generated content.
- Publish clear terms, privacy information, and content/IP guidance before launch.

## 7. Quality requirements

- Mobile-first responsive behavior.
- Accessible semantic UI and keyboard navigation on Web.
- Typed API contracts and input validation.
- Automated tests for critical flows.
- Structured server logs without secrets or unnecessary personal data.
- Documented setup, deployment, and recovery procedures.

## 8. First release scope

The first milestone is a stable foundation, not the full AI suite:
- repository structure and technical documentation;
- working web application shell;
- mobile application shell;
- FastAPI health endpoint;
- shared API conventions;
- environment configuration examples with no real secrets.

The existing Shorts Planner remains available as a separate legacy prototype until a deliberate migration is approved.

## 9. Acceptance criteria for the foundation

- Existing root prototype files remain present and unchanged.
- Web, mobile, and backend have separate, understandable entry points.
- Backend exposes a health endpoint.
- No real credentials are committed.
- Architecture and roadmap are documented.
- A new contributor can identify how each app is intended to run.
