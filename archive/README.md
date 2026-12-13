# Homoleen Code Archive

This folder is the clearly labeled home for legacy experiments and historical snapshots. It is separate from the active campus application and the current engine workspace.

## Archived snapshot
- `prototypes/newsroom-enhanced.html` — preserved here as a historical prototype snapshot. The original `prototypes/newsroom-enhanced.html` path is retained for compatibility because the repository README references it as a design reference.

## Not archived
The `demo/` directory is **active build source**, not obsolete code. The root `package.json` build scripts compile files from `demo/`, and `tsconfig.json` includes it. Moving it would break the current build. Other app files remain in place until dependency and deployment checks prove they are unused.

## Rules for future archiving
1. Confirm the file is not imported, routed, copied, built, or referenced by deployment configuration.
2. Preserve a copy or Git history before moving it.
3. Update documentation and links in the same change.
4. Run typecheck, build, and smoke tests after the move.
5. Never delete the only copy of legacy work.

## Current navigation
- [Active Homoleen Engine](../homoleen-engine/)
- [Archived newsroom prototype snapshot](prototypes/newsroom-enhanced.html)
