#!/usr/bin/env python3
"""Normalize Persian/Arabic-script text for search, storage and display."""
import re, sys

MAP = str.maketrans({"ي": "ی", "ك": "ک", "ة": "ه", "ؤ": "و", "إ": "ا", "أ": "ا"})
DIGITS = str.maketrans("0123456789٠١٢٣٤٥٦٧٨٩", "۰۱۲۳۴۵۶۷۸۹۰۱۲۳۴۵۶۷۸۹")

def normalize(text: str, persian_digits: bool = True) -> str:
    text = text.translate(MAP)
    if persian_digits:
        text = text.translate(DIGITS)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" +([،؛؟!.])", r"\1", text)
    text = text.replace("\u200c ", "\u200c").replace(" \u200c", "\u200c")
    return text.strip()

if __name__ == "__main__":
    keep = "--keep-digits" in sys.argv
    data = " ".join(a for a in sys.argv[1:] if not a.startswith("--")) or sys.stdin.read()
    print(normalize(data, persian_digits=not keep))
