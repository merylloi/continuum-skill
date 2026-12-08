# Security policy

Continuum is an instruction set and local helper, not a sandbox. An agent with write access can bypass local controls, rewrite files or tamper with its own reports. Keep the skill, scope policy, validation tools, backup and baseline under independent trusted control when enforcement matters. Review actual diffs and tests. Do not let automated checks replace approval.

Context can contain proprietary details, personal data, credentials and sensitive file paths. `.continuum/` starts ignored by Git. Review all context and handoffs before sharing. The inventory excludes several common secret filenames and directories but does not detect all secrets, and the handoff tool does not redact content automatically. Excluded paths may still appear in inventory metadata. Never upload unreviewed context or logs. Keep source backups secure.

Report suspected vulnerabilities privately to the repository maintainer through GitHub's private vulnerability reporting if enabled. Do not include real secrets or private project files in public reports.
