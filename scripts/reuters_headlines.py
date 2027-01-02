#!/usr/bin/env python3
"""Print recent Reuters headlines (World, then US), newest first, via Google News RSS.

Usage: python3 scripts/reuters_headlines.py [days]   (default 3)

Headlines only: reuters.com itself is not reachable from the routine's sandbox.
Use them to choose stories, never as a source of facts. See CLAUDE.md.
"""
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 3
FEEDS = {"WORLD": "site:reuters.com/world -site:reuters.com/world/us",
         "US & POLITICS": "site:reuters.com/world/us"}

failed = False
for name, query in FEEDS.items():
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": f"{query} when:{DAYS}d", "hl": "en-US", "gl": "US", "ceid": "US:en"})
    print(f"\n== REUTERS {name}, last {DAYS} days ==")
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            items = ET.fromstring(r.read()).findall("./channel/item")
        rows = sorted({(parsedate_to_datetime(i.findtext("pubDate")),
                        i.findtext("title").removesuffix(" - Reuters"))
                       for i in items if "reuters.com" in i.find("source").get("url", "")},
                      reverse=True)
    except Exception as e:
        failed = True
        print(f"FEED FAILED: {e}")
        continue
    if not rows:
        print("(no headlines returned)")
    for when, title in rows:
        print(f"{when.astimezone(PT):%a %b %d %H:%M PT}  {title}")
sys.exit(failed)
