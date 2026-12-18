"""Build the catalog change list and aggregate public check results."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "b252b1f619e4e34b65261eadc70b02528cd63c72"
STATUSES = ("ok", "redirect", "domain change", "possibly missing", "unconfirmed", "review")
HEADER = "[All bookmarks](../ALL.md) | [Home](../README.md)"


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()[:24]


def changes(rows):
    old = json.loads((ROOT / "scripts/baseline.json").read_text("utf8"))
    current = {digest(row["url"]): row for row in rows}
    if len(current) != len(rows):
        raise ValueError("Duplicate catalog URLs")
    added = current.keys() - old.keys()
    removed = old.keys() - current.keys()
    changed = {key for key in current.keys() & old.keys()
               if digest(json.dumps(current[key], sort_keys=True)) != old[key][1]}
    lines = ["# What’s changed", "", HEADER, "",
             "## New in the collection", "",
             "[Four new browser packs](packs.md) · [Ten security decisions](scenarios.md) · [Three printable cheat sheets](cheatsheets.md) · [Link health](health.md)", "",
             "## Bookmark changes", "",
             f"Compared with the [December 18, 2026 catalog](https://github.com/scottalt/senior-securityengineer-cybersecuritybookmarks/blob/{BASE}/ALL.md) ({len(old)} bookmarks).",
             "Changes accumulate from that snapshot. A replacement URL counts as one removal and one addition. Edits include labels, descriptions and category changes.", "",
             f"**{len(current)} bookmarks** · {len(added)} added · {len(changed)} updated · {len(removed)} removed"]
    for heading, keys in (("Added", added), ("Updated", changed), ("Removed", removed)):
        if keys:
            lines.extend(["", "## " + heading, ""])
            for key in sorted(keys, key=lambda k: (current[k]["title"] if k in current else old[k][0], k)):
                if key in current:
                    item = current[key]
                    lines.append(f"- [{item['title']}]({item['url']}) · {item['category']}")
                else:
                    lines.append("- " + old[key][0])
    if not (added or removed or changed):
        lines.extend(["", "The catalog matches the snapshot. See the [initial repair notes](link-review.md) for the last round of fixes."])
    return "\n".join(lines) + "\n"


def expected(rows):
    jobs = [(row["url"], False) for row in rows if "/blob/main/templates/" not in row["url"]]
    jobs.extend((e.attrib["xmlUrl"], True) for e in ET.parse(ROOT / "feeds.opml").findall(".//outline[@xmlUrl]"))
    return jobs


def summarize(report, rows):
    results = report["results"]
    jobs = expected(rows)
    if Counter((r["url"], r["feed"]) for r in results) != Counter(jobs):
        raise ValueError("Incomplete or mismatched scan")
    if any(r["status"] not in STATUSES for r in results):
        raise ValueError("Unknown check status")
    stamp = datetime.fromisoformat(report["utc"]).astimezone(timezone.utc)
    return [stamp.date().isoformat(), *[
        [counts[s] for s in STATUSES]
        for counts in (Counter(r["status"] for r in results if r["feed"] is kind)
                       for kind in (False, True))]]


def health(summary, rows):
    date, pages, feeds = summary
    stamp = datetime.strptime(date, "%Y-%m-%d").date().isoformat()
    jobs = expected(rows)
    for kind, values in enumerate((pages, feeds)):
        if (len(values) != len(STATUSES) or any(type(n) is not int or n < 0 for n in values)
                or sum(values) != sum(feed == kind for _, feed in jobs)):
            raise ValueError("Invalid totals")
    lines = ["# Link and feed health", "", HEADER, "",
             f"Checked **{stamp} UTC** · {sum(pages)} external bookmarks · {sum(feeds)} feeds. Local template files are excluded.", "",
             "| Result | Bookmarks | Feeds |", "| --- | ---: | ---: |"]
    for status, p, f in zip(STATUSES, pages, feeds):
        lines.append(f"| {status.capitalize()} | {p} | {f} |")
    lines.extend(["", "OK means the server responded successfully. Feeds also had to parse and contain entries. Redirects are counted separately. A timeout, a block or a missing page needs a human check before anything is removed.",
                  "", "See the [check logs](https://github.com/scottalt/senior-securityengineer-cybersecuritybookmarks/actions/workflows/bookmarks.yml) for exceptions and the [manual review notes](link-review.md) for past decisions."])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", type=Path, help="Export validated check totals to GitHub Actions")
    parser.add_argument("--check", action="store_true", help="Check the change list without writing")
    args = parser.parse_args()
    rows = json.loads((ROOT / "catalog.json").read_text("utf8"))
    if args.summary:
        data = summarize(json.loads(args.summary.read_text("utf-8-sig")), rows)
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf8") as out:
            print("totals=" + json.dumps(data), file=out)
        return
    dest = ROOT / "docs/changes.md"
    page = changes(rows)
    if args.check:
        if dest.read_text("utf8") != page:
            raise SystemExit("Run python3 -I scripts/reports.py to refresh docs/changes.md")
        return
    dest.write_bytes(page.encode())
    if os.environ.get("CHECK_TOTALS"):
        data = json.loads(os.environ["CHECK_TOTALS"])
        (ROOT / "docs/health.md").write_bytes(health(data, rows).encode())


if __name__ == "__main__":
    main()
