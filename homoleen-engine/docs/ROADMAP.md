# Homoleen Universal Campus Engine Roadmap

## Phase 0: Foundation
- [x] Create isolated public-safe scaffold
- [x] Add integration catalog and agent rules
- [ ] Add automated schema validation and secret scanning
- [ ] Document current campus engine and deployment boundaries

## Phase 1: Audit and architecture
- Inventory existing campus repository, runtime, rendering engine, hosting, data model, and build process.
- Identify reusable components before choosing new technology.
- Decide the canonical 3D runtime based on current code and mobile performance.
- Define asset formats, versioning, provenance, licensing, and rollback.

## Phase 2: Integration gateway
- Build provider adapters behind a server-side API.
- Add MCP server discovery and connection health checks.
- Add brokered credential access, least-privilege scopes, approvals, audit logs, and revocation.
- Track free quotas, paid usage, and estimated costs before execution.

## Phase 3: World production
- Art direction and reference management.
- PBR material and texture pipeline.
- Buildings, interiors, furniture, terrain, vegetation, lighting, weather, and water.
- NPC creation, dialogue, schedules, animation, and behavior.
- Asset preview, compare, approve, version, restore, and export.

## Phase 4: Learning and campus operations
- Classrooms, curriculum, teacher/tutor workflows, assessments, attendance, and student portfolios.
- Campus services, events, auditorium, library, museums, and social spaces.
- Age-appropriate access, family controls, safeguarding, privacy, and reporting.

## Phase 5: Immersive and mobile
- Touch-first navigation and accessible controls.
- Performance budgets for common phones and tablets.
- AR capability detection and supported-device fallbacks.
- Spatial interactions and optimized asset streaming.

## Phase 6: Verification and release
- Automated tests, accessibility checks, performance tests, and security review.
- Staging preview and human approval.
- Deployment with rollback.
- Before/after screenshots and concise deployment changelog.

## Release rule
No phase is considered complete solely because files exist. Each phase needs working implementation, documented limitations, and verification in the target environment.
