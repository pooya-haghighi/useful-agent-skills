---
name: safe-tool-call
description: Check a shell or tool command before running it. Use before any destructive, irreversible, network, or credential-touching command an agent is about to execute. Returns allow, review, or block with a named reason.
---

# Safe Tool Call

Before executing a command that deletes, overwrites, uploads, installs, or touches credentials, run:

```bash
python3 scripts/check.py "<the exact command>"
```

- **block** — do not run it. Tell the user which signal fired and propose a safer alternative.
- **review** — show the user the exact command and the reason, and wait for explicit approval.
- **allow** — no known dangerous pattern; still prefer the least destructive form of the command.

This is a heuristic alarm, not a sandbox. When in doubt, treat review as block.
