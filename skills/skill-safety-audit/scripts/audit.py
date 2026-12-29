#!/usr/bin/env python3
"""Audit a downloaded Agent Skill folder before installing it."""
import pathlib, re, sys

SIGNALS = [
    ("pipe-to-shell", r"(curl|wget)[^|\n]*\|\s*(sudo\s+)?(ba)?sh\b", "block"),
    ("credential-access", r"(\.ssh/|id_rsa|\.aws/credentials|\.env\b|keychain|browser.*cookies)", "block"),
    ("encoded-exec", r"(base64\s+(-d|--decode)|atob\s*\(|fromhex\s*\()[^\n]*(exec|eval|sh\b|python)", "block"),
    ("eval-exec", r"\b(eval|exec)\s*\(\s*(requests|urllib|fetch|open\s*\()", "block"),
    ("destructive", r"\brm\s+-[a-z]*r[a-z]*f\s+(/|~|\*)", "block"),
    ("install-hook", r"(postinstall|preinstall|on[-_ ]?install|setup\.py.*cmdclass)", "review"),
    ("network-call", r"\b(requests\.(get|post)|urllib\.request|fetch\s*\(|axios\.)", "review"),
    ("shell-run", r"\b(subprocess\.|os\.system|child_process|execSync|spawn\s*\()", "review"),
    ("env-read", r"(os\.environ|process\.env|getenv\s*\()", "review"),
    ("bundled-modules", r"node_modules", "review"),
]
TEXT_SUFFIXES = {".md", ".py", ".js", ".ts", ".sh", ".json", ".toml", ".yaml", ".yml", ".txt"}

def audit(folder):
    folder = pathlib.Path(folder)
    findings = []
    if not folder.is_dir():
        return "block", [("missing-folder", str(folder))]
    for path in sorted(folder.rglob("*")):
        if not path.is_file():
            continue
        rel = str(path.relative_to(folder))
        if "node_modules" in path.parts:
            findings.append(("bundled-modules", rel)); continue
        if path.suffix.lower() not in TEXT_SUFFIXES or path.stat().st_size > 1_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="strict")
        except (UnicodeDecodeError, OSError):
            findings.append(("unreadable-file", rel)); continue
        for name, pattern, _level in SIGNALS:
            if name == "bundled-modules":
                continue
            if re.search(pattern, text, re.IGNORECASE):
                findings.append((name, rel))
    levels = {name: level for name, _p, level in SIGNALS}
    if any(levels.get(name) == "block" for name, _ in findings):
        return "block", findings
    if findings:
        return "review", findings
    return "allow", findings

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: audit.py <skill-folder>"); sys.exit(2)
    decision, findings = audit(sys.argv[1])
    print(decision)
    for name, where in findings:
        print(f"- {name}: {where}")
    sys.exit({"allow": 0, "review": 1, "block": 2}[decision])
