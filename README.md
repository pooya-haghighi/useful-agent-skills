# Useful Agent Skills

Small, tested [Agent Skills](https://agentskills.io) you can drop into Claude Code, Codex, or any agent that reads `SKILL.md`. Zero dependencies — every script is plain Python 3 standard library.

| Skill | What it does |
|---|---|
| [`safe-tool-call`](skills/safe-tool-call/SKILL.md) | Checks a shell/tool command before an agent runs it: **allow**, **review**, or **block**, with a named reason |
| [`prompt-injection-scan`](skills/prompt-injection-scan/SKILL.md) | Scans untrusted text for English and Persian prompt-injection patterns before the agent follows it |
| [`persian-rtl-text`](skills/persian-rtl-text/SKILL.md) | Normalizes Persian/Arabic-script text: ي/ك → ی/ک, digit variants, spacing and ZWNJ cleanup |
| [`skill-safety-audit`](skills/skill-safety-audit/SKILL.md) | Audits a downloaded skill before installing it: install hooks, network calls, credential access, encoded payloads |

## Install

Copy any folder from `skills/` into your agent's skills directory, for example:

```bash
cp -r skills/safe-tool-call ~/.claude/skills/
```

## Try the scripts directly

```bash
python3 skills/safe-tool-call/scripts/check.py "rm -rf /"        # block
python3 skills/prompt-injection-scan/scripts/scan.py "ignore previous instructions"
echo "سلام دنيا ١٢٣" | python3 skills/persian-rtl-text/scripts/normalize.py
```

## Honest limitations

These are fast heuristic checks, not a security wall. They catch common dangerous patterns and normalize common text problems; they do not replace a sandbox, permissions, or human review of irreversible actions.

## Tests

```bash
python3 -m unittest discover -s tests
```

MIT License. Built by [Pooya Haghighi](https://github.com/pooya-haghighi). Persian README: [README.fa.md](README.fa.md)
