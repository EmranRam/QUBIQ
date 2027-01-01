# QUBIQ — Roadmap

**Product direction:** unified international AI ecosystem  
**Interface:** central assistant + specialist modules  
**AI strategy:** hybrid provider approach  
**Launch ambition:** public release, delivered in readiness-gated stages

## Phase 0 — Product and foundation
- [x] Approve QUBIQ brand and Web + iOS + Android direction.
- [x] Preserve the original Shorts Planner prototype.
- [x] Approve Product Vision 1.0: unified interface, hybrid AI, public ambition.
- [x] Document target architecture and product requirements.
- [ ] Verify and complete web, mobile, and backend starter applications.
- [ ] Add CI, tests, and environment configuration.
- [ ] Agree on API contracts and design system.

## Phase 1 — Unified workspace
- [ ] Build responsive application shell and navigation.
- [ ] Add central assistant interface and direct module entry points.
- [ ] Implement authentication and account settings.
- [ ] Implement project creation, listing, editing, and deletion.
- [ ] Define shared asset metadata and project relationships.
- [ ] Add clear loading, empty, error, and offline states.

## Phase 2 — AI Core
- [ ] Define provider-neutral task contracts.
- [ ] Integrate the first external text provider server-side.
- [ ] Add provider routing configuration and safe error normalization.
- [ ] Add task history, usage accounting, quotas, and cost visibility.
- [ ] Add prompt/content safety and abuse controls.
- [ ] Test provider failure and fallback behavior.

## Phase 3 — First end-to-end workflow
- [ ] Deliver a useful Writer workflow inside a saved project.
- [ ] Allow users to edit, save, and version outputs.
- [ ] Add assistant-to-module handoff with user-visible confirmation.
- [ ] Measure activation, completion, quality, latency, and cost.

## Phase 4 — Image, Voice, and Translate
- [ ] Add image provider adapter and media storage.
- [ ] Add voice/narration and transcription adapter.
- [ ] Add translation and localization workflows.
- [ ] Add rights, consent, and safety controls.
- [ ] Preserve project links between scripts, images, audio, and translations.

## Phase 5 — Video and Studio
- [ ] Add asynchronous generation jobs and worker queue.
- [ ] Add video provider adapter.
- [ ] Build scene/asset arrangement and editing workflows.
- [ ] Add export pipeline and progress reporting.
- [ ] Track dependencies when source assets change.

## Phase 6 — Mobile and global readiness
- [ ] Implement shared project workflows in iOS and Android clients.
- [ ] Add interface localization and locale-aware formatting.
- [ ] Test accessibility, mobile permissions, and network resilience.
- [ ] Evaluate proprietary models/components only where evidence supports investment.

## Phase 7 — Public release
- [ ] Complete security, privacy, safety, and rights review.
- [ ] Publish terms, privacy policy, support, and data deletion processes.
- [ ] Complete load, reliability, backup, and recovery tests.
- [ ] Validate provider costs, limits, and commercial sustainability.
- [ ] Run staged external testing, resolve critical issues, and launch publicly.

## Delivery principles

- Build one verified vertical slice at a time.
- The public launch is the ambition; unfinished capabilities must remain clearly marked and unavailable.
- Do not enable expensive generation before cost accounting, quotas, safety, and provider terms are in place.
- Prefer external providers first; proprietary model development is an evidence-based later decision.
- Keep the original root-level Shorts Planner files intact unless a deliberate migration is approved.
