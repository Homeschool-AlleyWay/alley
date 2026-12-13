# Secrets, Agent Access, and Safety

This repository is public. Treat every committed byte as public.

## Never commit
- API keys, OAuth refresh/access tokens, passwords, private keys, signing secrets
- database connection strings containing credentials
- student/family personal data or private generated assets
- raw environment files such as `.env`, `.env.local`, or production config dumps

## Required design
1. Store secret values in a server-side secret manager.
2. Keep only secret *references* and environment-variable names in source control.
3. Route agent credential requests through a backend broker.
4. Authenticate agents and issue short-lived, task-scoped grants.
5. Log provider, agent identity, purpose, timestamp, permission scope, and outcome, but never log secret values.
6. Require approval for paid actions, production changes, destructive operations, and sensitive data access.
7. Support immediate revocation by agent, provider, and credential.
8. Rotate credentials after suspected exposure and remove leaked values from provider systems.

## Important
A public integration catalog can be visible to every agent without granting every agent unrestricted use of every credential. Broad discovery and centrally mediated authorization are separate capabilities.
