"""Build the combined index and browser imports from the guides."""
import argparse
import json
import hashlib
from html import escape, unescape
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
# Smaller packs stay hand-picked. The full import follows the guide index.
PACKS = {
    "beginner": ("Cybersecurity basics", {
        "Learn by doing": {
            "README": ["TryHackMe", "KC7 KQL 101"],
            "DETECTION": ["Microsoft KQL tutorial", "Microsoft Sentinel fundamentals"],
        },
        "Find your next role": {
            "RESUME": ["CyberSeek", "scottaltiparmak.com/resume-templates"],
            "CAREERS": ["NIST NICE Framework", "Meetup", "ISC2 chapters"],
        },
        "Listen and read": {"NEWS": ["Darknet Diaries", "Risky Business", "Security Now"]},
    }),
    "engineering": ("Security engineering", {
        "Cloud and identity": {"CLOUD": [
            "Microsoft Entra roles", "Conditional Access report-only mode",
            "AWS IAM best practices", "Google Cloud IAM", "GitHub Actions OIDC"]},
        "Logging and detection": {"DETECTION": [
            "OWASP Logging Cheat Sheet", "Microsoft Entra sign-in logs",
            "AWS CloudTrail event fields", "Google Cloud Audit Logs", "Elastic Common Schema"]},
        "Application security": {
            "AI": ["GitHub push protection", "OWASP authorization guide", "Supabase row level security"],
            "FRAMEWORKS": ["OWASP ASVS", "NIST Secure Software Development Framework"],
        },
        "Response and recovery": {"RESPONSE": [
            "NIST SP 800-61 Rev. 3", "Microsoft phishing playbook", "NIST recovery guide",
            "AWS Backup restore testing", "Google SRE postmortems"]},
    }),
    "soc": ("SOC and detection engineering", {
        "Understand the event": {"DETECTION": [
            "Microsoft Entra sign-in logs", "AWS CloudTrail event fields", "Google Cloud Audit Logs"]},
        "Review detection quality": {"DETECTION": [
            "MITRE D3FEND", "Sentinel rule simulation", "Sentinel rule health", "Sentinel false positives"]},
        "Hand off an incident": {"RESPONSE": [
            "Microsoft phishing playbook", "Google SRE incident roles", "Atlassian communication templates",
            "Google SRE postmortems"]},
    }),
    "cloud": ("Cloud security", {
        "Microsoft Entra": {
            "CLOUD": ["Microsoft Entra roles", "Microsoft Entra PIM", "Conditional Access report-only mode"],
            "IDENTITY": ["Microsoft Entra access reviews", "Enterprise application ownership"]},
        "AWS": {"CLOUD": ["AWS IAM best practices", "AWS IAM Access Analyzer"],
                "IDENTITY": ["AWS IAM credential reports"], "RESPONSE": ["AWS recovery validation"]},
        "Google Cloud": {"CLOUD": ["Google Cloud IAM", "Google Cloud service accounts"],
                         "DETECTION": ["Google Cloud Audit Logs"]},
        "Deployment identity": {"CLOUD": ["GitHub Actions OIDC"]},
    }),
    "student": ("Student field guide", {
        "Understand the basics": {"FUNDAMENTALS": [
            "MDN on how the web works", "Cloudflare’s DNS introduction", "MIT’s Missing Semester",
            "Pro Git on version control"]},
        "Make sense of a sign-in": {"DETECTION": [
            "Microsoft Entra sign-in logs", "Microsoft KQL tutorial", "KC7"]},
        "Find a community": {"CAREERS": ["OWASP chapters", "Security BSides", "ISC2 volunteering"]},
        "Describe your work": {"RESUME": ["CyberSeek", "scottaltiparmak.com/resume-templates"]},
    }),
    # Manually checked reading list. Recheck access before changing the selection.
    "free": ("Free reading without a sign-in", {
        "How computers communicate": {"FUNDAMENTALS": [
            "MDN on how the web works", "Cloudflare’s DNS introduction", "MIT’s Missing Semester",
            "Pro Git on version control", "The Python tutorial"]},
        "What email authentication proves": {"EMAIL": [
            "Gmail authentication checks", "Microsoft 365 email authentication"]},
        "Who has access": {"AI": ["OWASP authorization guide"]},
        "How teams recover": {"RESPONSE": [
            "Google SRE incident roles", "NIST recovery guide", "Google SRE postmortems"]},
    }),
    "personal": ("Personal security", {
        "Secure your accounts": {
            "ATTACK": ["Google Security Checkup", "Passkeys"],
            "PRIVACY": ["2FA Directory", "Bitwarden", "2FAS"],
        },
        "Scams and recovery": {
            "NEWS": ["FTC Consumer Alerts"],
            "PRIVACY": ["Have I Been Pwned", "FTC account recovery guide"],
        },
        "Privacy": {"PRIVACY": ["Global Privacy Control", "Google Results About You", "Privacy Guides"]},
        "Fraud and identity theft (US)": {
            "ATTACK": ["FTC Report Fraud"], "PRIVACY": ["Credit freeze", "IdentityTheft.gov"]},
    }),
}


def pack_folders(groups):
    folders = {}
    seen = set()
    for folder, guides in groups.items():
        folders[folder] = []
        for guide, labels in guides.items():
            source = (ROOT / (guide + ".md")).read_text(encoding="utf8")
            for label in labels:
                matches = set(re.findall(r"\[" + re.escape(label) + r"\]\(([^)]+)\)", source))
                if len(matches) != 1:
                    raise ValueError(f"{guide}: missing or ambiguous bookmark {label}")
                url = unescape(matches.pop())
                parts = urlsplit(url)
                if (not url.startswith("https://") or not parts.hostname or parts.username is not None
                        or re.search(r"[\s\\\x00-\x1f]", url) or url.rstrip("/") in seen):
                    raise ValueError(f"{guide}: invalid or duplicate bookmark {label}")
                seen.add(url.rstrip("/"))
                text = "Scott's resume templates" if label.startswith("scottaltiparmak.com/") else label
                folders[folder].append((text, url))
    return folders


def render_folders(title, folders, disclosure=None):
    name = escape("Scott Altiparmak | " + title)
    rows = ["<!DOCTYPE NETSCAPE-Bookmark-file-1>",
            '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
            f"<TITLE>{name}</TITLE>", f"<H1>{name}</H1>", "<DL><p>",
            f"    <DT><H3>{name}</H3>", "    <DL><p>"]
    if disclosure:
        rows.insert(4, f"<p>{escape(disclosure)}</p>")
    for folder, links in folders.items():
        rows.extend([f"        <DT><H3>{escape(folder)}</H3>", "        <DL><p>"])
        for text, url in links:
            rows.append(f'            <DT><A HREF="{escape(url)}">{escape(text)}</A>')
        rows.append("        </DL><p>")
    return "\n".join(rows + ["    </DL><p>", "</DL><p>", ""])



REPO = "https://github.com/scottalt/senior-securityengineer-cybersecuritybookmarks"

LINK = re.compile(r"\[([^\]]+)\]\((https://(?:[^()\s]|\([^()]*\))+)\)")


def catalog():
    readme = (ROOT / "README.md").read_text(encoding="utf8")
    linked = set(re.findall(r"\]\(([A-Z]+\.md)(?:#[^)]*)?\)", readme))
    guides = sorted(ROOT / name for name in linked - {"ALL.md", "README.md"})
    for path in [*guides, ROOT / "README.md"]:
        key = path.stem
        title = "Scott’s picks and original tables" if key == "README" else key
        section = ""
        entries = {}
        for line in path.read_text(encoding="utf8").splitlines():
            if key == "README" and line.startswith("## Suggest a bookmark"):
                break
            if line.startswith("# ") and key != "README":
                title = re.sub(r"^# \W*", "", line)
            if line.startswith("##"):
                section = line.lstrip("# ").strip()
            if key == "README" and section in ("", "Find what you need"):
                continue
            if key == "TEMPLATES":
                line = line.replace("](templates/", f"]({REPO}/blob/main/templates/")
            for label, target in LINK.findall(line):
                url = unescape(target)
                parts = urlsplit(url)
                if not parts.hostname or parts.username is not None or re.search(r"[\\\x00-\x1f]", url):
                    raise ValueError(f"Invalid URL in {path.name}")
                if label.startswith("visible to other"):
                    label = "urlscan submission visibility"
                names = entries.setdefault(url, [])
                if label not in names:
                    names.append(label)
        if entries:
            yield key, title, list(entries.items())


# Editorial labels describe the resource linked, not the entire provider.
def directory(groups):
    result = {}
    picks = set()
    details = {}
    summaries = {
        "urlscan submission visibility": "Check who can see a submission before sharing a link.",
        "KC7": "Practice reading simulated logs and piecing together an investigation.",
        "MITRE ATT&CK": "Common terminology for describing observed adversary behavior.",
        "YouTube walkthrough": "Video companion to the mobile guide.",
        "Feedly": "Organize subscriptions into a personal reading list.",
        "feedly.com/i/cortex": "Import your feed subscriptions into Feedly.",
        "CyberDefenders": "Practice incident analysis in a dedicated training environment.",
        "scottaltiparmak.com/resume-templates": "Download résumé templates for different career stages.",
        "CyberSeek": "Explore roles and skills in the US cybersecurity job market.",
        "infosec.exchange": "A Mastodon community for security discussions.",
    }
    for key, category, entries in groups:
        source = (ROOT / (key + ".md")).read_text("utf8")
        if key == "README":
            intro = source.split('id="picks"')[1].split('id="-about-the-author"')[0]
            picks.update(url for _, url in LINK.findall(intro))
        for row in source.splitlines():
            if not row.startswith("|"):
                continue
            cells = row.split("|")
            if len(cells) < 4:
                continue
            if key == "TEMPLATES":
                row = row.replace("](templates/", f"]({REPO}/blob/main/templates/")
            for _, url in LINK.findall(row.split("|")[1]):
                text = LINK.sub(r"\1", cells[2]).replace("**", "").replace("`", "").strip()
                details.setdefault(unescape(url), (text, row))
                if "three labeled entries" in source and "`" in cells[1]:
                    picks.add(unescape(url))
        for url, names in entries:
            if url in result:
                if "KC7 KQL 101" in names:
                    result[url]["title"] = "KC7 KQL 101"
                    result[url]["level"] = "Beginner"
                continue
            title = " / ".join(names)
            desc, row = details.get(url, ("", ""))
            desc = desc or summaries.get(title, category)
            host = urlsplit(url).hostname
            platform = {"WINDOWS":"Windows","MOBILE":"Android"}.get(key, "Web")
            for pattern, name in [("iphone|ipad|ios\\b","iOS"), ("macos|mac os","macOS"),
                                  ("linux|ubuntu|red hat","Linux"), ("android","Android"),
                                  ("aws|amazon web","AWS"), ("azure|entra|microsoft 365","Microsoft"),
                                  ("google cloud","Google Cloud"), ("github","GitHub")]:
                if re.search(pattern, title, re.I):
                    platform = name
                    break
            if key == "MOBILE" and host == "support.apple.com":
                platform = "iOS"
            if key == "UNIX":
                platform = "macOS" if host == "support.apple.com" else "Linux"
            level = ("Beginner" if key in "CAREERS RESUME FUNDAMENTALS PRIVACY ATTACK NEWS EMAIL".split()
                     or "Beginner" in row or title in ("TryHackMe", "KC7 KQL 101") else
                     "Advanced" if key in ("ARCHITECTURE", "SUPPLY") else "Intermediate")
            cost = "Check access"
            if key in ("TEMPLATES","WINDOWS") or host.endswith((".gov",".gov.uk")) or host in (
                "learn.microsoft.com","support.apple.com","support.google.com","docs.github.com",
                "developer.mozilla.org","docs.aws.amazon.com","cloud.google.com","www.first.org",
                "owasp.org","cheatsheetseries.owasp.org","missing.csail.mit.edu","www.rfc-editor.org"
            ) or re.search(r"\bfree (guide|reference|lesson|reading|course)",row,re.I):
                cost = "Free" if key in ("WINDOWS","TEMPLATES") else "Free reading"
            if key in ("AI", "DETECTION", "RESPONSE", "FRAMEWORKS") or title in (
                "Google Phishing Quiz", "APWG Report Phishing", "MITRE ATT&CK", "Privacy Guides",
                "Sigma documentation", "CyberSeek", "Global Privacy Control", "Consumer Reports Security Planner",
                "Google Project Zero", "Citizen Lab", "Microsoft Security Blog", "CERT/CC Vulnerability Notes",
                "SANS Internet Storm Center", "Krebs on Security", "Schneier on Security", "Cisco Talos",
                "Unit 42", "Microsoft Threat Intelligence / Microsoft", "The DFIR Report / DFIR Report",
                "BleepingComputer", "Bruce Schneier’s Crypto-Gram", "FTC Consumer Alerts",
            ):
                cost = "Free reading"
            if title in ("Mullvad VPN", "IVPN"):
                cost = "Paid"
            if title in ("Mozilla Monitor", "NextDNS", "Firefox Relay", "Tuta", "Have I Been Pwned"):
                cost = "Freemium"
            if key == "TEMPLATES":
                platform = "Spreadsheet" if url.endswith((".xlsx", ".csv")) else "Markdown"
            if title in ("Incogni","DeleteMe","EasyOptOuts","Kanary","YubiKey"):
                cost = "Paid"
            if title in ("TryHackMe","Hack The Box","Optery","Proton Mail","Bitwarden","Proton Pass","Feedly","Proton VPN","Tuta","SimpleLogin","addy.io"):
                cost = "Freemium"
            if title in ("Darknet Diaries", "Risky Business", "Security Now", "Malicious Life",
                         "Smashing Security", "scottaltiparmak.com/resume-templates"):
                cost = "Free"
            if title.startswith("KC7"):
                cost = "Free guest access"
            if title in ("Firefox","Signal","KeePassXC","7-Zip","Wireshark","PowerToys","Microsoft PowerToys","Aegis Authenticator","uBlock Origin","Windows Terminal","WireGuard","Notepad++","Pi-hole"):
                cost = "Open source"
            if "account required" in row.lower():
                cost += " · Account required"
            result[url] = dict(title=title, url=url, category=category, description=desc,
                               level=level, cost=cost, platform=platform, pick=False)
    for url in picks & result.keys():
        result[url]["pick"] = True
    return result


def fingerprint(key):
    files = [ROOT / f"{key}.md"]
    if key == "TEMPLATES":
        files.extend(sorted((ROOT / "templates").glob("*")))
    digest = hashlib.sha256()
    for file in files:
        content = file.read_bytes()
        if file.suffix in (".md", ".csv"):
            content = content.replace(b"\r\n", b"\n")
        digest.update(content)
    return digest.hexdigest()


def combined():
    groups = list(catalog())
    checks = json.loads((ROOT / "reviews.json").read_text("utf8"))
    readme = (ROOT / "README.md").read_text(encoding="utf8")
    resources = directory(groups)
    notice = re.search(r"^> \*\*Before you use these tools\*\*\n> (.+)$", readme, re.M)
    if not notice:
        raise ValueError("Missing tool disclosure in README")
    disclosure = notice.group(1)
    page = ["<!-- Generated by scripts/export_bookmarks.py -->", "# All bookmarks", "",
            "[Browse by task](README.md#find-what-you-need) · [Smaller collections](docs/packs.md)", "",
            "Use **Ctrl+F** or **Cmd+F** to find a name. On your phone, use **Find on Page**.",
            notice.group(0), "",
            " · ".join(f"[{title}](#guide-{key.lower()})" for key, title, _ in groups)]
    folders = {}
    seen = set()
    for key, title, entries in groups:
        page.extend(["", f'<a id="guide-{key.lower()}"></a>', "", f"## {title}", "",
                     f"[Read the guide]({key}.md) · [Back to top](#all-bookmarks)", ""])
        check = checks.get(key, {})
        if check.get("hash") == fingerprint(key):
            page.extend([f"Last link check {check['date']} · {check['summary']}", ""])
        else:
            page.extend(["Links changed or awaiting verification.", ""])
        folder = []
        for url, names in entries:
            label = " / ".join(names)
            item = resources[url]
            tags = [item["level"], item["cost"], item["platform"]]
            if item["pick"]:
                tags.insert(0, "Scott’s pick")
            target = url.replace(REPO + "/blob/main/templates/", "templates/")
            page.append(f"- [{label}]({target}) · " + " · ".join(tags))
            if url not in seen:
                seen.add(url)
                folder.append((label, url))
        if title in folders:
            raise ValueError(f"Duplicate folder name: {title}")
        folders[title] = folder
    page.extend(["", "[Import bookmarks into your browser](docs/import.md) | [Back to top](#all-bookmarks)"])
    data = json.dumps(list(resources.values()), ensure_ascii=False, indent=2) + "\n"
    return "\n".join(page) + "\n", render_folders("All bookmarks", folders, disclosure), data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if exports need rebuilding")
    args = parser.parse_args()
    outputs = {}
    preview = ["# Smaller collections", "", "[All bookmarks](../ALL.md) | [Browse by task](../README.md#find-what-you-need)", "",
               " · ".join(f"[{name}](#pack-{key})" for key, (name, _) in PACKS.items())]
    notes = {
        "free": "These pages were readable without signing in on December 18, 2026. Some services they describe cost money.",
        "student": "KC7 offers guest access. Event costs and registration requirements vary.",
        "cloud": "Changes require authorized access. Some features require a paid plan.",
        "soc": "Live logs require authorized access. Sentinel features may incur costs.",
        "beginner": "Some labs require an account or a subscription. Only practice where you have permission.",
        "engineering": "Use approved accounts and test data. Some features require paid licenses.",
        "personal": "Some recovery services require an account. Fraud resources are US-specific.",
    }
    for key, (name, groups) in PACKS.items():
        folders = pack_folders(groups)
        outputs[ROOT / "downloads" / (key + ".html")] = render_folders(name, folders)
        preview.extend(["", f'<a id="pack-{key}"></a>', "", f"## {name}", "", notes[key]])
        for heading, links in folders.items():
            preview.extend(["", f"### {heading}", ""])
            preview.extend(f"- [{label}]({url})" for label, url in links)
        preview.extend(["", "[Back to collections](#smaller-collections)"])
    preview.extend(["", "[Import bookmarks into your browser](import.md)", ""])
    outputs[ROOT / "docs/packs.md"] = "\n".join(preview)
    outputs[ROOT / "ALL.md"], outputs[ROOT / "downloads/all.html"], outputs[ROOT / "catalog.json"] = combined()
    for path, data in outputs.items():
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf8") != data:
                raise SystemExit(f"Stale {path.name}. Run python3 scripts/export_bookmarks.py")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data.encode())
        print(path.name, "checked" if args.check else "generated")
