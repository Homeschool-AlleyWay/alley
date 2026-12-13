# Homoleen Universal Campus Engine

A public-safe integration and architecture workspace for building the Homoleen campus.

This folder is intentionally isolated from the existing campus application. It contains integration metadata, architecture, agent operating guidance, and setup scaffolding. It does **not** contain API keys, access tokens, passwords, private student data, or production credentials.

## Mission

Coordinate the tools and systems needed to design, build, populate, teach in, operate, and improve Homoleen:

- 3D world engine, terrain, buildings, interiors, and interactive objects
- Visual art direction, image generation, PBR materials, textures, and asset pipelines
- NPC intelligence, dialogue, schedules, animation, and accessibility
- Landscaping, lighting, weather, sound, and environmental simulation
- Education, curriculum, classrooms, tutors, assessments, and student experiences
- AR and mobile experiences
- Family, identity, privacy, safeguarding, and social systems
- Hosting, APIs, MCP servers, observability, testing, and automation

## Repository boundaries

- The existing campus remains the deployed product.
- This folder is a planning and integration layer, not a replacement campus.
- Integrations must be added incrementally and tested before production use.
- Never make a live campus change merely because an integration is available.
- Never store secret values in this public repository.

## Structure

- `architecture/`: system boundaries and design decisions
- `registry/`: machine-readable integration catalog
- `agents/`: agent operating rules and tool-discovery process
- `security/`: credential, privacy, and approval requirements
- `workflows/`: repeatable development and asset workflows
- `docs/`: implementation roadmap and testing standards

## Credential model

The registry may contain provider names, public documentation links, capability labels, and environment-variable **names**. Secret values belong in a server-side secret manager or deployment platform. Agents should receive short-lived, task-scoped access through a broker where possible. Do not expose secrets to browser code, prompts, logs, screenshots, Git history, or public build artifacts.

## Status

Foundation scaffold only. No external API has been authenticated, no MCP server has been deployed, no paid service has been enabled, and no campus deployment has been changed.
