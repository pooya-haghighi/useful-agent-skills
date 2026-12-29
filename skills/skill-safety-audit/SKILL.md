---
name: skill-safety-audit
description: Audit a downloaded Agent Skill before installing it. Scans SKILL.md and bundled scripts for install-time execution, network calls, credential access, obfuscated payloads and destructive commands. Use before installing any skill from GitHub, skills.sh or a zip file.
---

# Skill Safety Audit

Popularity is not safety. Before installing a skill, audit the exact folder you downloaded:

```bash
python3 scripts/audit.py path/to/downloaded-skill
```

- **block** — do not install. The report names the file and signal; delete the folder.
- **review** — read the flagged lines yourself and decide; a legitimate skill explains why it needs network or shell access.
- **allow** — no known dangerous pattern found. Still check the source repository is the official one.

Text-only skills (just SKILL.md, no scripts) are the safest. A skill that runs code on install, reads credential folders, or hides its payload in encoded blobs should never be installed on a machine with real accounts.
