#!/usr/bin/env python3
"""Print every closing quote in archive/ from the last N days (default 90), newest first."""
import datetime
import html
import pathlib
import re
import sys

days = int(sys.argv[1]) if len(sys.argv) > 1 else 90
cutoff = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
for f in sorted((pathlib.Path(__file__).parent.parent / "archive").glob("*.html"), reverse=True):
    if f.stem < cutoff:
        break
    m = re.search(r'<(div|blockquote|section|p)[^>]*class="[^"]*quote[^"]*"[^>]*>(.*?)</\1>', f.read_text(), re.S)
    text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", m[2])).split()) if m else "(NOT FOUND - check by hand)"
    print(f"{f.stem}  {text}")
