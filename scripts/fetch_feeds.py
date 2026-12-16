#!/usr/bin/env python3
"""Print recent entries from config/feeds.txt as Markdown. Standard library only.

The window starts 26 hours ago, or at the last digest if that is older (max 72 h).
Override it with: fetch_feeds.py --hours 48
"""
import argparse, concurrent.futures, datetime as dt, html, pathlib, re, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
UTC = dt.timezone.utc


def parse_date(text):
    text = (text or "").strip()
    for parse in (parsedate_to_datetime,
                  lambda t: dt.datetime.fromisoformat(t.replace("Z", "+00:00"))):
        try:
            d = parse(text)
            return d if d.tzinfo else d.replace(tzinfo=UTC)
        except (ValueError, TypeError, IndexError):
            pass
    return None


def plain(text, limit):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit] + ("..." if len(text) > limit else "")


def links(text):
    found = re.findall(r'<a\s[^>]*?href="(https?://[^"]+)"[^>]*>(.*?)</a>', text or "", re.S)
    return [(plain(label, 150), html.unescape(url)) for url, label in found if plain(label, 150)]


def window_hours(now):
    days = sorted(p.name[:10] for p in (ROOT / "news").glob("*/????-??-??-*.md"))
    previous = [d for d in days if d < now.date().isoformat()]
    if not previous:
        return 26
    last = dt.datetime.fromisoformat(previous[-1] + "T06:00:00+00:00")
    return min(72, max(26, (now - last).total_seconds() / 3600 + 1))


def load(feed):
    req = urllib.request.Request(feed["url"], headers={"User-Agent": "Mozilla/5.0 (news-archive digest)"})
    for attempt in (1, 2):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                root = ET.fromstring(r.read())
            break
        except Exception as e:  # reported in the output, never fatal
            error = f"{type(e).__name__}: {e}"
    else:
        return None, error
    entries = []
    for el in root.iter():
        if el.tag.split("}")[-1] not in ("item", "entry"):
            continue
        f = {}
        for c in el:
            name = c.tag.split("}")[-1]
            if name == "link":
                if c.get("rel", "alternate") == "alternate":
                    f.setdefault("link", c.get("href") or c.text)
            else:
                f.setdefault(name, c.text)
        date = next((d for k in ("pubDate", "published", "updated", "date")
                     if (d := parse_date(f.get(k)))), None)
        entries.append((date, plain(f.get("title"), 200), (f.get("link") or "").strip(),
                        f.get("description") or f.get("summary") or f.get("content"),
                        f.get("encoded") or f.get("content") or f.get("description")))
    return (entries, None) if entries else (None, "feed contains no entries")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float)
    ap.add_argument("--chars", type=int, default=500, help="summary length per entry")
    args = ap.parse_args()
    now = dt.datetime.now(UTC)
    since = now - dt.timedelta(hours=args.hours or window_hours(now))

    feeds = []
    for line in (ROOT / "config/feeds.txt").read_text().splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            p = [x.strip() for x in line.split("|")] + ["", ""]
            feeds.append(dict(category=p[0], name=p[1], url=p[2], fallback=p[3], options=p[4]))

    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        results = list(pool.map(load, feeds))

    print(f"Window: {since:%Y-%m-%d %H:%M} to {now:%Y-%m-%d %H:%M} UTC\n")
    for feed, (entries, error) in zip(feeds, results):
        print(f"## [{feed['category']}] {feed['name']}")
        if error:
            print(f"FAILED: {error}")
            if feed["fallback"]:
                print(f"Fallback page: {feed['fallback']}")
        else:
            recent = [e for e in entries if e[0] and e[0] >= since]
            print(f"{len(recent)} recent of {len(entries)}")
            for date, title, link, text, body in recent:
                print(f"- {date:%m-%d %H:%M} | {title} | {link}\n  {plain(text, args.chars)}")
                if "links" in feed["options"]:
                    for label, url in links(body):
                        print(f"  - {label} | {url}")
        print()


if __name__ == "__main__":
    main()
