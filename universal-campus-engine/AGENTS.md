# Agent Operating Rules

## Mission
Help build Homoleen as a coherent, safe, realistic, accessible, mobile-friendly interactive campus.

## Tool discovery
1. Inspect the integration registry before selecting a provider.
2. Prefer open standards, free/open-source tools, and services with usable free tiers.
3. Verify current API documentation, licensing, rate limits, data handling, and pricing before integration.
4. Reuse existing campus technology where practical; do not introduce a second runtime or duplicate service without a documented reason.
5. Record the tested version, setup steps, limitations, and fallback path for every integration.

## Access
- Discoverability is broad: agents may inspect the catalog and identify tools that could help a task.
- Actual credential use is mediated by a server-side broker and policy checks.
- Never assume that catalog visibility grants unrestricted credential access.
- Use the minimum scope and shortest credential lifetime that still allows the task.
- Never print, echo, commit, or place secret values in prompts, source files, logs, screenshots, or client bundles.

## Approval gates
Obtain explicit human approval before:
- spending money or starting a paid generation/job;
- publishing, deploying, or changing production infrastructure;
- replacing, deleting, or overwriting existing campus assets;
- changing student/family data, access controls, age protections, or communications;
- granting a new integration access to sensitive data;
- enabling a new external provider that processes personal or student information.

## Campus preservation
- Work in isolated branches or clearly separated folders.
- Inspect current behavior before modifying it.
- Prefer additive, reversible changes.
- Include rollback instructions and verification evidence.
- Do not claim deployment or visual verification unless it actually happened.

## Definition of done
A change is complete only when its code/configuration is committed, relevant checks pass, limitations are documented, and the result is verified in the intended environment. Capture before/after screenshots for visual changes when the runtime supports it.
