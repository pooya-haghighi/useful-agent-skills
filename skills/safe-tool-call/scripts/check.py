#!/usr/bin/env python3
"""Classify a command as allow / review / block with named signals."""
import re, sys

BLOCK = [
    ("destructive-delete", r"\brm\s+(-[a-z]*r[a-z]*f|-[a-z]*f[a-z]*r)\s+(/|~|\*|\.)"),
    ("pipe-to-shell", r"(curl|wget)[^|]*\|\s*(sudo\s+)?(ba)?sh\b"),
    ("credential-path", r"(\.ssh/|\.env\b|id_rsa|\.aws/credentials)"),
    ("disk-wipe", r"\b(mkfs|dd\s+.*of=/dev/)"),
    ("fork-bomb", r":\(\)\s*\{\s*:\|:&\s*\};:"),
    ("destructive-sql", r"\b(drop\s+(table|database)|truncate\s+table)\b"),
    ("force-push", r"git\s+push\b[^\n]*(--force|-f\b)"),
    ("chmod-777", r"chmod\s+(-R\s+)?777\b"),
]
REVIEW = [
    ("delete", r"\b(rm|del|rmdir|unlink)\b"),
    ("sudo", r"\bsudo\b"),
    ("upload", r"\b(curl|wget|scp|rsync)\b[^\n]*(-F|--upload-file|-T|@)"),
    ("install", r"\b(pip|npm|apt|brew)\s+(install|add)\b"),
    ("overwrite-redirect", r">\s*[^\s>|]+"),
]

def check(command: str) -> tuple[str, list[str]]:
    low = command.lower()
    hits = [name for name, pat in BLOCK if re.search(pat, low)]
    if hits:
        return "block", hits
    hits = [name for name, pat in REVIEW if re.search(pat, low)]
    if hits:
        return "review", hits
    return "allow", []

if __name__ == "__main__":
    cmd = " ".join(sys.argv[1:]) or sys.stdin.read()
    decision, signals = check(cmd)
    print(decision + (": " + ", ".join(signals) if signals else ""))
    sys.exit({"allow": 0, "review": 1, "block": 2}[decision])
