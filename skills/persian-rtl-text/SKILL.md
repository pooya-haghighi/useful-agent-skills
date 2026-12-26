---
name: persian-rtl-text
description: Normalize Persian and Arabic-script text before searching, comparing, storing, or displaying it. Fixes Arabic ي/ك, mixed digit sets, stray spacing and ZWNJ issues. Use for any Persian user input, search query, or generated Persian text.
---

# Persian RTL Text

Persian text typed on Arabic keyboards, copied from PDFs, or mixed with English digits breaks search and matching. Normalize first:

```bash
echo "سلام دنيا ١٢٣" | python3 scripts/normalize.py
# سلام دنیا ۱۲۳
```

Rules applied: ي→ی, ك→ک, ة→ه, Arabic-Indic and Latin digits → Persian digits (optional flag `--keep-digits`), repeated spaces collapsed, space before punctuation removed, ZWNJ kept where it belongs (می‌خواهم stays one word).

Normalize both sides of any comparison — stored text and query — or matching will silently miss.
