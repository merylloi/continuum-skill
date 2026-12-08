# Context budget and cross-agent transfer

## Load progressively
- L1: START and STATE, mandatory rules and session status. Keep these short, avoid redundant facts.
- L2: task-specific modules and dependencies, approvals and relevant tests. Follow references; include exact source identifiers.
- L3: historical evidence, archive, detailed architecture, deep recovery. Load only when necessary.

Adaptive documentation budget targets: ultra-lite 500, lite 1,500, standard 4,000, advanced 10,000 estimated tokens. Deep recovery may exceed these. These are targets, not provider quotas. Increase budget or split a task if essential evidence does not fit; never truncate a required safety rule. Local assembly uses UTF-8 byte length as a deliberately conservative rough estimate (not tokenizer output). Actual model input, output, reasoning and tool use can differ substantially. Measure real usage only where provider data exists.

## Handoff procedure
1. Verify project state and saved checkpoint; report missing source/history. Select only relevant records and exact paths. Sanitize content with human review; do not export secrets or raw histories by default.
2. Generate a portable handoff containing purpose, version evidence, authorized task, strict rules, relevant module context, dependencies, test expectations, unresolved items, backup reference and next action. Keep source code separately backed up; provide the necessary source files with a handoff.
3. For coding agents, install the continuum skill folder per host documentation, place the context in project root .continuum/, and point existing repository instructions at it without replacing them. No universal guarantee of auto-activation.
4. For ordinary AI chat, paste or attach the handoff plus relevant source files. Instruct: "Apply Continuum rules in this handoff. Verify available context, work only within my authorized scope, disclose missing tools and evidence, stop on blocked gates, and record a compact checkpoint." Manual chats cannot technically prevent unauthorized suggestions or verify changes not provided.
5. Receiver returns short preflight report (available evidence, project/versions, scope, capabilities, blockers), then acts only on authorized task. For new tasks, retrieve new relevant context rather than assuming handoff covers everything.

## Efficiency measurement
Compare the same task and baseline with/without skill: actual input/output tokens when exposed, skill startup cost, file reads, tool result size, correctness, tests, scope violations and time. Report method, sample size and missing metrics. Do not advertise speculative usage savings as measured. Concise prose and reduced context do not guarantee quota savings.
