# Homoleen Repository Reuse Audit

Audit date: 2026-12-13  
Scope: all five repositories returned by the connected GitHub account. This is a source review, not a runtime QA sign-off.

## Repositories reviewed

| Repository | Visibility | Current evidence | Recommendation |
|---|---|---|---|
| [alley](https://github.com/Homeschool-AlleyWay/alley) | Public | Main Homoleen/UNIFY campus code, Three.js and Phaser experiences, NPC and classroom systems, curriculum, phone/PWA, newsroom, family/parent views, Supabase client/config, Netlify build | Keep as the current campus product/source of truth. Add improvements through tested, isolated changes. |
| [Unisim2](https://github.com/Homeschool-AlleyWay/Unisim2) | Public | Maple Grove Phaser school simulator, React wrapper, curriculum and dialogue data, NPC routines, A* navigation, broadcast system, parent dashboard, self-paced schedule logic, character system, 3D classroom | Treat as a feature donor/reference. Port only capabilities that solve a confirmed gap in alley. Do not merge the entire app: its workspace/API scaffolding and Phaser/React architecture differ from alley's build. |
| [Alleybuilderio](https://github.com/Homeschool-AlleyWay/Alleybuilderio) | Private | React/Vite/Express starter, TypeScript, shared API types, Zod, Vitest, Radix UI/Tailwind components, server-side route pattern; GrowthPath educational framework identified in commit history | Reuse selected admin/dashboard patterns, validation and testing practices. Do not replace the campus runtime with this starter. |
| [Pixel-School-Simulator](https://github.com/Homeschool-AlleyWay/Pixel-School-Simulator) | Public | Repository is empty | No code to reuse yet. Keep as a placeholder or leave untouched. |
| [demo-repository](https://github.com/Homeschool-AlleyWay/demo-repository) | Private | Minimal README, index page and package manifest only | No substantial campus, education or engine capability identified. No merge recommended. |

## Strongest existing work to preserve in alley

The repository contains a broad set of already-built campus modules. The root README and source tree identify:
- 3D hallway/campus, auditorium, classroom, dorm, field-trip and town/commons experiences.
- NPC roster, avatar customization, dialogue/social memory, schedules and navigation.
- Curriculum packs, classroom lessons, placement/catch-up learning and class scheduling.
- Student/parent pages, phone/PWA, mail and notifications.
- Newsroom, broadcast and generated report-video pipeline.
- Asset-generation scripts, art previews, tests and Netlify build configuration.

Useful entry points:
- [Campus README](https://github.com/Homeschool-AlleyWay/alley/blob/main/README.md)
- [Living world prototype](https://github.com/Homeschool-AlleyWay/alley/blob/main/homoleen-living-world.html)
- [NPC trial](https://github.com/Homeschool-AlleyWay/alley/blob/main/homoleen-npc-trial.html)
- [Visual art direction lock](https://github.com/Homeschool-AlleyWay/alley/blob/main/docs/HOMOLEEN_VISUAL_ART_DIRECTION_LOCK.md)
- [NPC trial review](https://github.com/Homeschool-AlleyWay/alley/blob/main/docs/HOMOLEEN_NPC_TRIAL_REVIEW.md)
- [Art style and asset pipeline](https://github.com/Homeschool-AlleyWay/alley/blob/main/docs/ART_STYLE.md)
- [Netlify build](https://github.com/Homeschool-AlleyWay/alley/blob/main/netlify.toml)

Important quality constraint: the visual-art-direction document explicitly distinguishes the approved concept art from the current procedural runtime assets. Do not market the concept renders as shipped 3D fidelity. Require actual desktop and Android gameplay captures before calling the art direction complete.

## Best donor features and disposition

### Port candidates from Unisim2
1. **Parent oversight workflow** — source review shows alley's current parent page supports family-account sign-in, child profiles, parent access to family chats/mail, and realtime message/thread updates. It does not visibly establish a structured daily learning report with assignment evidence, attendance, review history and supportive follow-up. Unisim2's parent dashboard is the strongest candidate to study for those missing reporting functions. Adapt it to Homoleen's family model and existing data; do not copy the donor's punitive rule that blocks a student's future classes/tests when a parent misses a report. Use supportive reminders and configurable family policies instead.
2. **Self-paced scheduling logic** — compare against alley's existing class-times and lesson flow. Consider the reusable daily-plan/window functions only if flexible scheduling is genuinely missing. Keep schedule rules age/grade configurable and avoid hard-coded punitive attendance.
3. **NPC routine and navigation patterns** — Unisim2 has daily NPC routines and A* tile pathfinding. Alley already documents its own scheduled NPCs and A* movement, so compare behavior and performance before adopting. Port only missing tests or algorithms, not a second NPC system.
4. **Curriculum and dialogue data organization** — compare schemas and content coverage. Merge only unique, reviewed curriculum packs and reusable schema/data validators, preserving age-band appropriateness and provenance.
5. **Broadcast pipeline** — alley already has a newsroom and generated report videos. Reuse Unisim2's broadcast sequencing/audio ideas only where they improve reliability or accessibility.

### Reuse candidates from Alleybuilderio
1. Radix UI/Tailwind component patterns for future parent, educator and administrator dashboards.
2. Express server route structure and shared TypeScript API contracts for server-only integrations.
3. Zod validation patterns for API inputs, settings and provider responses.
4. Vitest/testing conventions and typed build pipeline.
5. GrowthPath lifecycle/data-model ideas only after reviewing the actual source and mapping them to Homoleen's existing student/portfolio records.

Do not transplant its full dependency tree into the campus app. Its Vite/React/Express starter is a separate architecture and could increase bundle size and maintenance cost.

## Integration rules

- Keep alley as the current user-facing campus until a deliberate product split is approved.
- Keep the engine workspace as architecture, registry, integration adapters and build tooling, not a second campus front end.
- For every port: create a branch, document source and license, define interfaces, add tests, run typecheck/build/smoke tests, and capture real desktop/mobile evidence.
- Never copy .env files, tokens, credentials, private student data or production database exports.
- Never overwrite a working feature merely to unify frameworks.
- Record each feature as one of: existing and verified; existing but needs QA; missing; candidate to port; intentionally deferred.

## Security finding requiring attention

The private Alleybuilderio repository's root directory listing includes a tracked .env file. Its contents were deliberately not opened or copied during this audit. Confirm whether it contains real credentials. If it does, rotate those credentials, remove the file from tracked history where appropriate, and move secrets to the host's encrypted environment/secret manager. A private repository is not a secret vault.

## Next implementation sequence

1. Add automated secret scanning and CI checks before moving code.
2. Prototype structured parent learning reports in an isolated branch, reusing the donor's reporting concepts but not its punitive gating.
3. Compare the donor self-paced schedule with current Homoleen class scheduling and document any genuine gap.
4. Establish asset provenance/licensing and a repeatable GLB/PBR pipeline.
5. Add staging QA on Android and desktop before any production promotion.
