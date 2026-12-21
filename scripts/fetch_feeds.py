#!/usr/bin/env python3
"""Read the feeds in config/feeds.txt and print recent entries as Markdown.

    fetch_feeds.py            entries since the last digest (26 to 72 hours)
    fetch_feeds.py --log      same, and append one line per feed to logs/feeds.csv
    fetch_feeds.py --hours 48
    fetch_feeds.py --check URL [URL...]   test candidate feeds, log nothing

Standard library only. Reads RSS, Atom and the Hugging Face daily papers JSON API.
"""
import argparse, concurrent.futures, csv, datetime as dt, html, json, pathlib, re, time
import urllib.error, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG = ROOT / "logs" / "feeds.csv"
LOG_FIELDS = ["feed_id", "start", "end", "http_code", "retries", "bytes", "items", "recent", "error"]
UTC = dt.timezone.utc
MAX_RETRIES = 3
HEADERS = {
    # A common desktop browser: some sites refuse unknown clients.
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/rss+xml, application/atom+xml, application/xml;q=0.9, "
              "application/json;q=0.9, text/xml;q=0.8, */*;q=0.5",
    "Accept-Language": "en-US,en;q=0.9",
}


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


def parse_entries(body):
    """Return [(date, title, link, summary, html_body)] from RSS, Atom or HF papers JSON."""
    if body.lstrip()[:1] in (b"[", b"{"):
        entries = []
        for item in json.loads(body):
            paper = item.get("paper", item)
            when = paper.get("submittedOnDailyAt") or item.get("publishedAt") or paper.get("publishedAt")
            votes = paper.get("upvotes")
            title = plain(paper.get("title") or item.get("title"), 200)
            entries.append((parse_date(when), f"{title} ({votes} upvotes)" if votes is not None else title,
                            f"https://huggingface.co/papers/{paper.get('id', '')}",
                            paper.get("summary") or "", ""))
        return entries
    entries = []
    for el in ET.fromstring(body).iter():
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
    return entries


def fetch(url):
    """Fetch and parse with up to MAX_RETRIES retries. Returns a result dict."""
    res = dict(start=dt.datetime.now(UTC), http_code=0, retries=0, bytes=0, entries=None, error="")
    for attempt in range(MAX_RETRIES + 1):
        res["retries"] = attempt
        retry_after = 2 * 3 ** attempt                      # 2, 6, 18 seconds
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read()
                res.update(http_code=r.status, bytes=len(body))
            res["entries"] = parse_entries(body)
            res["error"] = "" if res["entries"] else "no entries"
            if res["entries"]:
                break
        except urllib.error.HTTPError as e:
            res.update(http_code=e.code, bytes=len(e.read() or b""), error=f"HTTP {e.code}")
            if e.code != 429 and e.code < 500:
                break                                       # 4xx will not change on retry
            if e.code == 429 and (e.headers.get("Retry-After") or "").isdigit():
                retry_after = min(30, int(e.headers["Retry-After"]))
        except (ET.ParseError, json.JSONDecodeError, ValueError) as e:
            res.update(entries=None, error=f"parse error: {e}"[:120])
        except Exception as e:  # network errors, timeouts
            res["error"] = f"{type(e).__name__}: {e}"[:120]
        if attempt < MAX_RETRIES:
            time.sleep(retry_after)
    res["end"] = dt.datetime.now(UTC)
    return res


def window_hours(now):
    days = sorted(p.name[:10] for p in (ROOT / "news").glob("*/????-??-??-*.md"))
    previous = [d for d in days if d < now.date().isoformat()]
    if not previous:
        return 26
    last = dt.datetime.fromisoformat(previous[-1] + "T06:00:00+00:00")
    return min(72, max(26, (now - last).total_seconds() / 3600 + 1))


def stamp(t):
    return f"{t:%Y-%m-%dT%H:%M:%S}.{t.microsecond // 1000:03d}Z"


def load_config():
    feeds = []
    for line in (ROOT / "config/feeds.txt").read_text().splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            p = [x.strip() for x in line.split("|")] + ["", ""]
            feeds.append(dict(id=p[0], category=p[1], name=p[2], url=p[3], fallback=p[4], options=p[5]))
    return feeds


def check(urls):
    """Test candidate feeds: are they reachable, and how often do they publish?"""
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for url, r in zip(urls, pool.map(fetch, urls)):
            dated = sorted(d for d, *_ in r["entries"] or [] if d)
            per_week = ""
            if len(dated) >= 2 and dated[-1] > dated[0]:
                per_week = f", {7 * (len(dated) - 1) / max(1, (dated[-1] - dated[0]).days):.1f} posts/week"
            newest = f", newest {dated[-1]:%Y-%m-%d}" if dated else ""
            status = "OK" if r["entries"] else f"FAILED ({r['error']})"
            print(f"{status} | HTTP {r['http_code']}, {r['retries']} retries, {r['bytes']} bytes, "
                  f"{len(r['entries'] or [])} entries{newest}{per_week} | {url}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float)
    ap.add_argument("--chars", type=int, default=500, help="summary length per entry")
    ap.add_argument("--log", action="store_true", help="append results to logs/feeds.csv")
    ap.add_argument("--check", nargs="+", metavar="URL", help="test candidate feeds")
    args = ap.parse_args()
    if args.check:
        return check(args.check)

    now = dt.datetime.now(UTC)
    since = now - dt.timedelta(hours=args.hours or window_hours(now))
    feeds = load_config()
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        results = list(pool.map(fetch, [f["url"] for f in feeds]))

    print(f"Window: {since:%Y-%m-%d %H:%M} to {now:%Y-%m-%d %H:%M} UTC\n")
    rows = []
    for feed, r in zip(feeds, results):
        recent = [e for e in r["entries"] or [] if e[0] and e[0] >= since]
        print(f"## [{feed['category']}] {feed['name']}")
        if r["entries"] is None or not r["entries"]:
            print(f"FAILED: {r['error']} (HTTP {r['http_code']}, {r['retries']} retries)")
            if feed["fallback"]:
                print(f"Fallback page: {feed['fallback']}")
        else:
            print(f"{len(recent)} recent of {len(r['entries'])}")
            for date, title, link, summary, body in recent:
                print(f"- {date:%m-%d %H:%M} | {title} | {link}\n  {plain(summary, args.chars)}")
                if "links" in feed["options"]:
                    for label, url in links(body):
                        print(f"  - {label} | {url}")
        print()
        rows.append(dict(feed_id=feed["id"], start=stamp(r["start"]), end=stamp(r["end"]),
                         http_code=r["http_code"],
                         retries=r["retries"], bytes=r["bytes"], items=len(r["entries"] or []),
                         recent=len(recent), error=r["error"]))

    if args.log:
        LOG.parent.mkdir(exist_ok=True)
        new = not LOG.exists()
        with LOG.open("a", newline="") as f:
            w = csv.DictWriter(f, LOG_FIELDS)
            if new:
                w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
