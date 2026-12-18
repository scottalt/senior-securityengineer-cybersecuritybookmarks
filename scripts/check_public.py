"""Report public link and feed health. Never rewrite or remove a bookmark."""
import argparse
import concurrent.futures
import runpy
from collections import Counter
from datetime import datetime, timezone
from http.client import HTTPSConnection
import ipaddress
import json
from pathlib import Path
import socket
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit, urljoin, quote

ROOT = Path(__file__).resolve().parents[1]


def check(url, feed=False, get=False, depth=0):
    p = urlsplit(url)
    if p.scheme != "https" or not p.hostname or p.username is not None or p.port not in (443, None):
        return "review", "unsupported URL"
    for addr in socket.getaddrinfo(p.hostname, 443, type=socket.SOCK_STREAM):
        if not ipaddress.ip_address(addr[4][0]).is_global:
            return "review", "non-public destination"
    path = quote(p.path or "/", safe="/%:@!$&'()*+,;=-._~")
    if p.query:
        path += "?" + quote(p.query, safe="=&%+/?;:,")
    conn = HTTPSConnection(p.hostname, timeout=15)
    try:
        conn.request("GET" if feed or get else "HEAD", path, headers={
            "User-Agent": "BookmarkMaintenance/1.0", "Accept-Encoding": "identity",
            "Accept": "application/rss+xml,application/atom+xml,application/xml,*/*" if feed else "text/html,*/*"})
        with conn.getresponse() as response:
            status = response.status
            if status in (403, 404, 405, 410) and not (feed or get):
                return check(url, get=True, depth=depth)
            if 300 <= status < 400:
                target = urlsplit(urljoin(url, response.getheader("Location", "")))
                kind = "domain change" if target.hostname != p.hostname else "redirect"
                if depth >= 4:
                    return "review", "too many redirects"
                final, note = check(target.geturl(), feed, get, depth + 1)
                if final not in ("ok", "redirect", "domain change"):
                    kind = final
                elif final == "domain change":
                    kind = final
                return kind, f"{status} to {target.hostname}, {note}"
            if status in (404, 410):
                if b"abusive automated request" in response.read(4096).lower():
                    return "unconfirmed", f"{status} automation blocked"
                return "possibly missing", str(status)
            if not 200 <= status < 300:
                return "unconfirmed", str(status)
            if feed:
                data = response.read(16_000_001)
                if len(data) > 16_000_000 or b"<!DOCTYPE" in data.upper():
                    return "review", "large feed or doctype"
                root = ET.fromstring(data)
                if root.tag.split("}")[-1] not in ("rss", "feed", "RDF"):
                    return "review", "unexpected feed format"
                if not any(e.tag.split("}")[-1] in ("entry", "item") for e in root.iter()):
                    return "review", "empty feed"
            return "ok", str(status)
    finally:
        conn.close()


def probe(job):
    url, feed = job
    try:
        status, detail = check(url, feed)
    except Exception as err:
        status, detail = "unconfirmed", type(err).__name__
    return {"url": url, "feed": feed, "status": status, "detail": detail}


def record(path):
    report = json.loads(path.read_text("utf-8-sig"))
    api = runpy.run_path(str(ROOT / "scripts/export_bookmarks.py"))
    results = {r["url"]: r["status"] for r in report["results"] if not r["feed"]}
    checks = {}
    for key, _, entries in api["catalog"]():
        if key == "TEMPLATES":
            for url, _ in entries:
                if not (ROOT / "templates" / url.split("/")[-1]).is_file():
                    raise ValueError("Missing template")
            summary = f"{len(entries)} local files present"
        else:
            states = Counter(results[url] for url, _ in entries)
            moved = states["redirect"] + states["domain change"]
            summary = f"{states['ok']} direct, {moved} redirected, {len(entries)-states['ok']-moved} inconclusive automated checks"
        checks[key] = {"hash": api["fingerprint"](key), "date": report["utc"][:10], "summary": summary}
    (ROOT / "reviews.json").write_bytes((json.dumps(checks, indent=2) + "\n").encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", type=Path)
    args = parser.parse_args()
    if args.record:
        return record(args.record)
    rows = json.loads((ROOT / "catalog.json").read_text("utf8"))
    feeds = ET.parse(ROOT / "feeds.opml").findall(".//outline[@xmlUrl]")
    jobs = [(r["url"], False) for r in rows if "/blob/main/templates/" not in r["url"]]
    jobs += [(f.attrib["xmlUrl"], True) for f in feeds]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(probe, jobs))
    print(json.dumps({"utc": datetime.now(timezone.utc).isoformat(),
                      "counts": Counter(r["status"] for r in results), "results": results}, indent=2))


if __name__ == "__main__":
    main()
