# Controlled development

## Preflight and authorization
Identify the requested outcome, mode, current project root, actual versions and environment capabilities. Read minimal START/STATE, session and relevant module records; follow dependency links. Detect stale/contradictory context and verify against source. Inspect existing dirty changes before writing; never erase them. Document exact authorized outcome, allowed paths, forbidden paths, assumptions, risks, test plan and backup location. The user's explicit request may authorize ordinary edits within its scope; do not manufacture approval, auto-approve scope expansion, or equate a scope file with authenticated approval. Ask for approval for consequential decisions, deployment, destructive operations, or uncertain scope.

## Gate enforcement
Use read-only discovery until scope is settled. Prefer a separate user-controlled branch/worktree and a committed or separately backed-up baseline. Save a fingerprint outside untrusted agent control. Keep policy, baseline and validation scripts protected; only the user or trusted CI should approve changes. A local check can be bypassed if the agent controls it. Compare post-change inventory and Git diff with authorized paths; validate semantic scope manually or with tests. No commit/release on failed mandatory checks. Do not silently change dependencies, architecture, schemas, security controls, unrelated UI, or other functionality.

## Implementation and testing
Choose the smallest safe change, retain existing behavior, and use atomic increments. Inspect callers and shared components to avoid hidden regressions. Run appropriate existing tests and targeted regression cases; record command, actual result, environment and commit. Avoid destructive test data; never run production actions merely to test. Do not fabricate outcomes. New tests and refactoring outside approved scope need authorization. If blocked, preserve progress, describe limitations and request guidance rather than bypassing a gate.

## Session checkpoint / sync
After each significant step save the authorized task, phase, last verified source state and backup reference, changed paths, actual test results, blockers, remaining steps and exact next action to .continuum/session.md. Update STATE and affected modules/history/roadmap, preserving evidence and prior fixes. Check timestamps/versions and flag stale records. If no filesystem, provide a compact checkpoint for the user to save manually. A sudden interruption may lose unsaved work; do not promise automatic recovery. Record a new fingerprint only after review; do not replace trusted baseline to conceal unexpected changes.

## Rollback
Identify specific trusted backup or commit and what would be lost. Do not execute reset, delete, restore, force-push or deployment without explicit authorization. Preserve current work and data as needed. Restore via project-appropriate approved mechanism, test, and record result. A fingerprint cannot restore source content.

## Completion report
Scope: approved/blocked | Checkpoint: reference/absent | Changes: paths | Tests: actual results/not run | Scope check: result/not run | Context sync: result | Remaining: ... | Next: ... . Report uncertainty and skipped checks even if it makes the result less concise. Never infer compliance solely from agent statements.
