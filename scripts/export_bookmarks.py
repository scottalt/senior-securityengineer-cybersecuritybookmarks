"""Build the three browser imports from named links in the guides."""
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
    name = escape("Scott Altiparmak | " + title)
    rows = ["<!DOCTYPE NETSCAPE-Bookmark-file-1>",
            '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
            f"<TITLE>{name}</TITLE>", f"<H1>{name}</H1>", "<DL><p>",
            f"    <DT><H3>{name}</H3>", "    <DL><p>"]
    seen = set()
    for folder, guides in groups.items():
        rows.extend([f"        <DT><H3>{escape(folder)}</H3>", "        <DL><p>"])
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
                rows.append(f'            <DT><A HREF="{escape(url)}">{escape(text)}</A>')
        rows.append("        </DL><p>")
    return "\n".join(rows + ["    </DL><p>", "</DL><p>", ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if exports need rebuilding")
    args = parser.parse_args()
    outputs = {ROOT / "downloads" / (key + ".html"): render(*group)
               for key, group in PACKS.items()}
    for path, data in outputs.items():
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf8") != data:
                raise SystemExit(f"Stale {path.name}. Run python3 scripts/export_bookmarks.py")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data.encode())
        print(path.name, data.count("<A HREF="), "bookmarks")
