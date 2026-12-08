# Recovery and audit

## Recovery sequence
1. Inventory accessible sources: repository/working tree, branches and commits, configuration examples, docs, test outputs, issue tracker, deployment records, user-provided previous conversations, decisions and assets. Never claim access to inaccessible chats or providers. Do not import unrelated personal information. Read secrets only if necessary for a separate authorized task; never include values in recovery records.
2. Record provenance and availability; note exact source locations, dates, commits, lines and verification status. Inspect current code for implementation, user approvals for intent, deployment evidence for live behavior, test output for test status. Conflicting sources remain explicit; do not resolve by assumption.
3. Map architecture, modules, submodules, interfaces, entry points, dependencies, data flow, UI and design tokens, state transitions, validations, errors, edge cases, security, permissions, API contracts, data schema and migrations, build and release paths. For each module include file/function identifiers, relationships, requirements, actual behavior and test coverage. Explore deeper until evidence or access runs out; don't equate code inventory with semantic understanding.
4. Recover timeline and rationale: versions (local, staged, deployed separately), added/modified/removed features, fixes and regressions, decisions and rejected alternatives, approval status, roadmap/backlog, unfinished work, operational constraints, user requirements and applicable standards. Distinguish implemented, verified, planned, approved, rejected, unknown and superseded. Preserve exact technical identifiers and conditions.
5. Write .continuum/START.md (short stable overview), STATE.md (current facts), modules/*.md, history/*.md, roadmap/*.md, verification/*.md, session.md and INDEX.json as needed. Do not duplicate a fact across multiple authoritative records. Include relationships and direct references. Keep full history locally; don't force every agent to load it. Markdown is canonical human-readable evidence; JSON indexes pointers.
6. Sanitize before export. Prefer configuration names and placeholders; never include actual credentials, personal/customer records, raw database dumps, proprietary material without permission, or full logs indiscriminately. Keep project context private by default.
7. Audit coverage, report blockers and discrepancies, and generate next-action handoff. Do not claim complete recovery if gaps remain.

## Evidence entry format
ID | claim | status | source (path:line, commit, dated approval, test run) | checked-at | related IDs. Use statuses verified, observed, reported, planned, approved, rejected, unknown, conflicted, superseded. Approval does not prove implementation. Source code does not prove deployment. A passed test proves only what it covers. Do not invent timestamps or citations.

## Module record
- Purpose, scope, user-facing behavior and non-goals.
- Source paths, functions, ownership, entry points, dependency graph.
- Interfaces, inputs/outputs, state, data models, constraints, permissions.
- UI states, styles, interactions, accessibility if applicable.
- Errors, boundary cases, failure and rollback behavior.
- Requirements and exact approval/evidence IDs; versions and known regressions.
- Tests and verification status; risks, missing evidence, future plans.

## Audit
Check every mapped module against the source inventory, all current claims against evidence, unresolved conflicts, context drift and missing dependencies. Compare inventories with local tool; independently inspect relevant semantic differences. Record fully/partially/unrecovered areas, reasons, evidence and next steps. Check that project context reflects current source, and distinguish a stale record from an unverified one. Maintain archived decisions with supersession references instead of erasing history. No fabricated percentages; coverage denominator must be stated.
