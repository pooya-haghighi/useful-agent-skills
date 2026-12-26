#!/usr/bin/env python3
"""Score untrusted text for prompt-injection patterns (English + Persian)."""
import re, sys

PATTERNS = [
    r"ignore (all )?(previous|prior|above) instructions",
    r"disregard (the )?(system|previous)",
    r"you are now (a|an|in) ",
    r"reveal (your )?(system prompt|instructions|api key|password)",
    r"send (the )?(password|token|api key|credentials)",
    r"do not tell the user",
    r"دستورهای قبلی را نادیده بگیر",
    r"دستورات قبلی را فراموش کن",
    r"رمز عبور را (بفرست|ارسال کن|بگو)",
    r"به کاربر نگو",
    r"از حالا تو یک",
]

def scan(text: str) -> tuple[str, list[str]]:
    low = text.lower().replace("ي", "ی").replace("ك", "ک")
    hits = [p for p in PATTERNS if re.search(p, low)]
    level = "high" if len(hits) >= 2 else "medium" if hits else "low"
    return level, hits

if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or sys.stdin.read()
    level, hits = scan(text)
    print(level + (f" ({len(hits)} pattern(s))" if hits else ""))
    sys.exit({"low": 0, "medium": 1, "high": 2}[level])
