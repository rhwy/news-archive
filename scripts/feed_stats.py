#!/usr/bin/env python3
"""Summarize logs/feeds.csv as Markdown tables: the last 7 days and all time.

    feed_stats.py                 week ending today (UTC)
    feed_stats.py --end 2026-12-21
"""
import argparse, csv, datetime as dt, pathlib, statistics

ROOT = pathlib.Path(__file__).resolve().parent.parent


def feeds():
    out = {}
    for line in (ROOT / "config/feeds.txt").read_text().splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            p = [x.strip() for x in line.split("|")]
            out[p[0]] = p[2]
    return out


def ok(row):
    return row["http_code"] == "200" and int(row["items"]) > 0


def table(rows, names, title):
    lines = [f"### {title}", ""]
    if not rows:
        return lines + ["No data yet.", ""]
    days = len({r["start"][:10] for r in rows})
    lines += [f"{len(rows)} fetches over {days} day(s).", "",
              "| Feed | Fetches | OK | Retries (avg) | Time s (avg) | Size KB (median) | Items (avg) | New/day | Empty 200 | Last OK | Last error |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|"]
    by_feed = {}
    for r in rows:
        by_feed.setdefault(r["feed_id"], []).append(r)
    order = list(names) + sorted(set(by_feed) - set(names))
    for fid in order:
        rs = by_feed.get(fid)
        if not rs:
            continue
        good = [r for r in rs if ok(r)]
        secs = [(dt.datetime.fromisoformat(r["end"][:-1]) - dt.datetime.fromisoformat(r["start"][:-1])).total_seconds() for r in rs]
        new_per_day = sum(int(r["recent"]) for r in good) / max(1, len({r["start"][:10] for r in rs}))
        empty = sum(1 for r in rs if r["http_code"] == "200" and int(r["items"]) == 0)
        last_ok = max((r["start"][:10] for r in good), default="never")
        errors = [r for r in rs if not ok(r)]
        last_err = f"{errors[-1]['start'][:10]}: {errors[-1]['error'] or 'HTTP ' + errors[-1]['http_code']}" if errors else ""
        name = names.get(fid, f"{fid} (not in config)")
        lines.append(
            f"| {name} | {len(rs)} | {100 * len(good) // len(rs)}% | "
            f"{statistics.mean(int(r['retries']) for r in rs):.1f} | {statistics.mean(secs):.1f} | "
            f"{statistics.median(int(r['bytes']) for r in rs) / 1024:.0f} | "
            f"{statistics.mean(int(r['items']) for r in rs):.0f} | {new_per_day:.1f} | {empty} | {last_ok} | {last_err} |")
    return lines + [""]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--end", help="last day of the week, YYYY-MM-DD (default: today, UTC)")
    args = ap.parse_args()
    end = dt.date.fromisoformat(args.end) if args.end else dt.datetime.now(dt.timezone.utc).date()
    start = end - dt.timedelta(days=6)
    path = ROOT / "logs" / "feeds.csv"
    rows = list(csv.DictReader(path.open())) if path.exists() else []
    week = [r for r in rows if start.isoformat() <= r["start"][:10] <= end.isoformat()]
    names = feeds()
    print("\n".join(
        table(week, names, f"This week ({start} to {end})")
        + table(rows, names, "All time")
        + ["OK means HTTP 200 with at least one entry. New/day counts entries published since the "
           "previous digest. Empty 200 means the server answered OK but sent no entries."]))


if __name__ == "__main__":
    main()
