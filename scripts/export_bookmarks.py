"""Build the combined index and browser imports from the guides."""
import argparse
from html import escape, unescape
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
# One reviewed selection per folder. Never export an entire guide implicitly.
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


def render(title, groups):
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
    return render_folders(title, folders)


def render_folders(title, folders):
    name = escape("Scott Altiparmak | " + title)
    rows = ["<!DOCTYPE NETSCAPE-Bookmark-file-1>",
            '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
            f"<TITLE>{name}</TITLE>", f"<H1>{name}</H1>", "<DL><p>",
            f"    <DT><H3>{name}</H3>", "    <DL><p>"]
    for folder, links in folders.items():
        rows.extend([f"        <DT><H3>{escape(folder)}</H3>", "        <DL><p>"])
        for text, url in links:
            rows.append(f'            <DT><A HREF="{escape(url)}">{escape(text)}</A>')
        rows.append("        </DL><p>")
    return "\n".join(rows + ["    </DL><p>", "</DL><p>", ""])



REPO = "https://github.com/scottalt/senior-securityengineer-cybersecuritybookmarks"
DOWNLOAD = REPO + "/raw/refs/heads/main/downloads/all.html"
LINK = re.compile(r"\[([^\]]+)\]\((https://(?:[^()\s]|\([^()]*\))+)\)")
# Keep specialized tools with their original scope and permission notes.
CONTEXT = {
    "README": r"Recon & OSINT|Exploitation & Pentest|Windows Privilege Escalation",
    "OSINT": r"aggregators|infrastructure|breach data|accounts|People search|Phone numbers|dorking",
    "MOBILE": r"pentest platforms|Network analysis|Traffic & API",
}
GUIDE_ONLY = {"CrackStation", "DeHashed", "Gophish", "Atomic Red Team", "Angry IP Scanner"}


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
            if key == "README" and section in ("", "Find what you need", "Download the bookmarks"):
                continue
            for label, target in LINK.findall(line):
                url = unescape(target)
                parts = urlsplit(url)
                if not parts.hostname or parts.username is not None or re.search(r"[\\\x00-\x1f]", url):
                    raise ValueError(f"Invalid URL in {path.name}")
                contextual = label in GUIDE_ONLY or bool(
                    key in CONTEXT and re.search(CONTEXT[key], section))
                if label.startswith("visible to other"):
                    label = "urlscan submission visibility"
                names, _, _ = entries.setdefault(url.rstrip("/"), ([], url, contextual))
                if label not in names:
                    names.append(label)
        if entries:
            yield key, title, list(entries.values())


def combined():
    groups = list(catalog())
    page = ["<!-- Generated by scripts/export_bookmarks.py -->", "# All bookmarks", "",
            f"[Home](README.md) · [Download browser bookmarks]({DOWNLOAD}) · [RSS feeds](feeds.opml)", "",
            "Use **Ctrl+F** or **Cmd+F** to find a name. On your phone, use **Find on Page**.",
            "Some tools stay in their original guides. Their names are searchable here and the browser import keeps a guide link in their place.", "",
            "Keep confidential files and private links out of public scanners. Only test systems you own or have permission to assess.", "",
            " · ".join(f"[{title}](#guide-{key.lower()})" for key, title, _ in groups)]
    folders = {}
    seen = set()
    for key, title, entries in groups:
        page.extend(["", f'<a id="guide-{key.lower()}"></a>', "", f"## {title}", "",
                     f"[Read the guide]({key}.md) · [Back to top](#all-bookmarks)", ""])
        folder = []
        contextual = []
        for names, url, keep in entries:
            label = " / ".join(names)
            if keep:
                contextual.append(label)
                continue
            page.append(f"- [{label}]({url})")
            if url.rstrip("/") not in seen:
                seen.add(url.rstrip("/"))
                folder.append((label, url))
        if contextual:
            page.extend(["", "**In the original guide** · " + " · ".join(contextual)])
            folder.append((title + " (guide)", f"{REPO}/blob/main/{key}.md"))
        if not folder:
            folder.append((title + " (guide)", f"{REPO}/blob/main/{key}.md"))
        if title in folders:
            raise ValueError(f"Duplicate folder name: {title}")
        folders[title] = folder
    return "\n".join(page) + "\n", render_folders("All bookmarks", folders)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if exports need rebuilding")
    args = parser.parse_args()
    outputs = {ROOT / "downloads" / (key + ".html"): render(*group)
               for key, group in PACKS.items()}
    outputs[ROOT / "ALL.md"], outputs[ROOT / "downloads/all.html"] = combined()
    for path, data in outputs.items():
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf8") != data:
                raise SystemExit(f"Stale {path.name}. Run python3 scripts/export_bookmarks.py")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data.encode())
        print(path.name, "checked" if args.check else "generated")
