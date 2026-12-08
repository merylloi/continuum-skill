<p align="center"><img src="assets/banner.svg" alt="Continuum — preserve context, protect systems, continue anywhere" width="100%" /></p>

<p align="center">
  <img src="https://img.shields.io/badge/version-0.1.0-2563eb" alt="Version 0.1.0" />
  <img src="https://img.shields.io/badge/status-early%20preview-d97706" alt="Early preview" />
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776ab" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/dependencies-zero-10b981" alt="Zero Python dependencies" />
  <img src="https://img.shields.io/badge/license-MIT-64748b" alt="MIT" />
</p>

<p align="center"><strong>Recover everything accessible. Load only what matters. Change only what is authorized.</strong></p>
<p align="center"><a href="#quick-start">Quick start</a> · <a href="#how-it-works">How it works</a> · <a href="#local-tools">Local tools</a> · <a href="#limitations">Limitations</a> · <a href="ROADMAP.md">Roadmap</a></p>

---

## Never start from zero again

Moving a project to another AI agent should not mean losing months of development history, repeating decisions, or risking working features. **Continuum** is a project-agnostic Agent Skill for recovering development knowledge, transferring it between agents, and continuing work with explicit scope and evidence.

It is designed for developers who change AI providers, switch between paid and free plans, work in interrupted sessions, or want their project knowledge to remain independent of any one conversation.

| Preserve | Optimize | Protect |
| :--- | :--- | :--- |
| Architecture, features, decisions, fixes, approvals, roadmap and exact next action. | Progressive context loading, concise communication, local deterministic tools. | Minimal patches, explicit scope, trusted checkpoints and actual verification. |

## How it works

<img src="assets/workflow.svg" alt="Recover, select context, authorize, validate and transfer" width="100%" />

Continuum uses three levels of context: a compact overview and state, task-relevant module knowledge, and an on-demand deep archive. It does not require loading the entire archive for every change. A token-efficiency layer activates before the remaining workflows.

<details>
<summary><strong>Explore the ten proposed engine responsibilities</strong></summary>

| Engine | Responsibility |
| --- | --- |
| 00 · Token efficiency | Reduce unnecessary context and output without skipping required checks. |
| 01 · Recovery | Recover accessible project evidence and mark gaps. |
| 02 · Context | Index and select relevant project knowledge. |
| 03 · Protection | Preserve existing features, architecture and security. |
| 04 · Continuity | Maintain session checkpoints and current state. |
| 05 · Transfer | Create portable task-specific handoffs. |
| 06 · Enforcement | Check authorized path scope against fingerprints. |
| 07 · Authority | Require user approval for consequential decisions. |
| 08 · Verification | Require real evidence, tests and explicit limitations. |
| 09 · Adaptation | Adapt the workflow to tools and context available. |

These are workflow responsibilities in the preview, not ten separately implemented automated engines.
</details>

## Quick start

**1. Obtain the skill.** Clone or download this repository.

```bash
git clone https://github.com/merylloi/continuum-skill.git
```

Install the `continuum/` directory (containing `SKILL.md`) using your coding agent's documented skill installation mechanism, or give the agent `continuum/SKILL.md` and its referenced guides. Do not assume native skill support in ordinary chat clients.

**2. Recover an existing project.** Open the project in its original development environment, where available. Ask the agent:

```text
Apply Continuum: recover the current project using all accessible source code,
development history and decisions. Record unknowns and conflicts. Keep
application files unchanged. Generate private project context in .continuum/.
```

Optional command convention for installed skills: `$continuum recover`. This is a prompt convention, not a universal shell command.

**3. Continue with another agent.** Transfer the relevant project files plus a sanitized handoff. Ask the new agent:

```text
Apply Continuum to the attached handoff and source files. Load only relevant
context. Verify available evidence and scope. Follow the mandatory gates.
Do not implement changes until I authorize the task. Report missing tools.
```

For a new task in a repository-aware agent, use `$continuum resume` where the host supports that invocation. Otherwise use plain language. Save checkpoints and update project context after each significant step.

## Local tools

Requires Python 3.9+; no third-party packages, network or paid API. The CLI supports deterministic operations while an AI or human performs semantic recovery. Run from this repository, replacing `/path/to/project` with your project directory. On Windows use an appropriate path and `py` if needed.

```bash
# Create private context templates (does not recover facts automatically).
python continuum/scripts/continuum.py --root /path/to/project init

# Save file fingerprints outside the project, ideally under user control.
python continuum/scripts/continuum.py --root /path/to/project checkpoint --output baseline.json

# Compare files after an authorized change.
python continuum/scripts/continuum.py --root /path/to/project audit --baseline baseline.json --scope scope.json

# Assemble selected context after recovery, without truncating it.
python continuum/scripts/continuum.py --root /path/to/project handoff --include modules/auth.md --budget 10000 --output HANDOFF.md
```

Create a user-reviewed `scope.json` outside the target project before running the scoped audit, e.g.:

```json
{"allow": ["src/auth/**", "tests/auth_test.py"], "deny": ["src/auth/secrets.py"]}
```

Rules match exact paths or an explicit directory prefix ending in `/**`. Denials override allowances. A successful path check does not verify semantics, excluded files, actual authorization or passing tests. Store real backups separately. The byte-based handoff ceiling is a conservative size proxy, not exact tokenizer output; review all exports for secrets before sharing. See [security guidance](SECURITY.md).

## What's included

```text
continuum/
  SKILL.md                       Compact activation and mandatory gates
  references/
    recovery.md                  Evidence, modules and audit workflow
    execution.md                 Authorization, validation and checkpoints
    transfer.md                  Progressive context and handoffs
  scripts/continuum.py           Local helper CLI
assets/                          Original README visuals
tests/                           Local tool regression tests
.github/                         CI and issue templates
```

Each target project receives a separate `.continuum/` folder with START, STATE, RULES, session, module, history, roadmap and verification records. It is ignored by Git by default to reduce accidental disclosure. Review before deliberately versioning any project context. Existing project source is not bundled in Continuum.

## Compatibility

| Environment | Available workflow |
| --- | --- |
| Agent Skills-compatible coding agent | Install skill, use project context and optional local tools. |
| Other filesystem-capable agent | Read Markdown instructions and run available local helpers. |
| Ordinary free or paid AI chat | Attach a small handoff and relevant files; manually review changes. |
| Local model | Supply portable Markdown and source files with suitable tooling. |

Host-specific installation and automatic activation vary. The skill uses the [Agent Skills format](https://agentskills.io/specification). No provider endorsement or native integration is claimed.

## Limitations

This is an **early working preview**, not a guarantee of complete recovery or perfect agent obedience. The implemented tools initialize context templates, hash eligible files, detect tracked drift, check path scope and assemble a handoff. Semantic recovery, approval decisions, tests of the target application, context synchronization and rollback require agent or user action. Excluded files are not checked for content changes. Fingerprints do not restore data. The CLI is not a security sandbox and cannot authenticate approvals; keep trusted controls outside the agent's write access. Plain chat cannot enforce filesystem permissions. No measured cross-agent or provider-quota savings are claimed yet.

## Development and contributing

Run the local tests:

```bash
python -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md) and [ROADMAP.md](ROADMAP.md). Contributions should preserve project independence, evidence integrity and minimal overhead. Do not include private project data in issues or fixtures.

## Credits & license

Concise communication concept inspired by [Caveman](https://github.com/JuliusBrussee/caveman). Continuum uses independently authored instructions and local tooling; no Caveman code is bundled. Licensed under [MIT](LICENSE).

<p align="center"><strong>Preserve context. Protect systems. Continue anywhere.</strong></p>
