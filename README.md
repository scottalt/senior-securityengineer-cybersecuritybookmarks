<a name="readme-top"></a>

# ![A Security Engineer’s Actual Bookmarks by Scott Altiparmak](docs/bookmarks.svg)

I’m [Scott Altiparmak](https://scottaltiparmak.com), a senior information security engineer. I worked in systems and networking before I moved into security. When someone asks me where to start, my first question is usually “What are you trying to do?”

**[📚 Show me everything](ALL.md)** · **[⬇️ Download all bookmarks](https://github.com/scottalt/senior-securityengineer-cybersecuritybookmarks/raw/refs/heads/main/downloads/all.html)** · **[🎯 Find what I need](#find-what-you-need)**

> **Before you use these tools**
> Some of these tools can cause real damage. Only test systems you own or have explicit permission to test. Stay within the agreed scope. Keep private files, internal URLs and password reset links out of public scanners. A bookmark is not an endorsement or a guarantee of safety.

**What gets fixed tonight if you have 2,400 findings and one maintenance window?** [See the decision and nine more scenarios](docs/scenarios.md).

[Printable cheat sheets](docs/cheatsheets.md) · [What’s new](docs/changes.md) · [Link health](docs/health.md)

## Find what you need

| I want to… | Where I’d look |
| --- | --- |
| Understand computers and networks | [IT fundamentals](FUNDAMENTALS.md) · [Linux and macOS](UNIX.md) |
| Check a suspicious invoice | [Email security and trust](EMAIL.md) |
| Decide what to patch first | [Vulnerability management](PATCHING.md) |
| Review an application before launch | [Security architecture](ARCHITECTURE.md) · [Software supply chain](SUPPLY.md) |
| Find out who still has access | [Identity and access management](IDENTITY.md) |
| Document a decision or show my work | [Download engineering templates](TEMPLATES.md) |
| Break into cybersecurity | [Learn from real incidents](LEARN.md) · [Practice in a lab](PRACTICE.md) · [Meet people locally](CAREERS.md) |
| Show what I can do | [Portfolio projects](PROJECTS.md) · [Free résumé templates](RESUME.md) |
| Work on a security team | [Cloud & identity](CLOUD.md) · [Detection & SOC](DETECTION.md) · [Incident response](RESPONSE.md) · [Standards & frameworks](FRAMEWORKS.md) |
| Protect myself or my family | [Recognize scams](ATTACK.md) · [Personal privacy](PRIVACY.md) · [Mobile security](MOBILE.md) · [Windows utilities](WINDOWS.md) |
| Share an app I built with AI | [Check who can see what](AI.md) |
| Understand what’s public about me | [Public information & privacy](OSINT.md) |
| Keep up with the news | [How I stay current](NEWS.md#-how-i-stay-current) · [Download my feed list](feeds.opml) |

**Just browsing?** [Show me everything in one list](ALL.md). Search by name with Ctrl+F, Cmd+F or Find on Page. The labels describe the linked material. Reading a guide can be free even when the product costs money. “Check access” means I haven’t confirmed the terms.

## Download the bookmarks

[Download the full collection](downloads/all.html) or pick a smaller set below. The full import saves each destination once. If a link appears in multiple guides, the import keeps it in the first folder where it appears.

| Collection | What's inside |
| --- | --- |
| [Student](downloads/student.html) | Follow a sign-in problem from the network to the logs, then show your work |
| [SOC analyst](downloads/soc.html) | Read logs, review a detection and hand off an incident |
| [Cloud security](downloads/cloud.html) | Entra, AWS, Google Cloud and deployment identity |
| [Free reading](downloads/free.html) | 11 guides you can read without paying or signing in |
| [Beginner](downloads/beginner.html) | 12 bookmarks for hands-on learning, finding a role and keeping up with the news |
| [Security engineering](downloads/engineering.html) | 20 references for cloud access, logging, app security and incident response |
| [Personal security](downloads/personal.html) | 14 resources for account protection, scams, privacy and recovery, with US fraud resources in a separate folder |

Open a collection on GitHub and click **Download raw file**. Keep the `.html` extension. In your desktop browser, import bookmarks or favorites from an HTML file and select the file you saved.

[Chrome instructions](https://support.google.com/chrome/answer/96816?hl=en) · [Edge instructions](https://support.microsoft.com/en-gb/edge/import-your-favorites-and-passwords-in-microsoft-edge) · [Firefox instructions](https://support.mozilla.org/en-US/kb/import-bookmarks-html-file)

[Check pack contents and access requirements](docs/packs.md). The files are snapshots. Importing again can create duplicates. For news subscriptions, use the [RSS feed list](feeds.opml) instead.

<a id="picks"></a>

## Scott’s picks

**If you’re learning the basics** · Beginner · Free and paid options<br>
[TryHackMe](https://tryhackme.com) helped me put what I was studying into practice. It’s easy to finish a room by following a walkthrough. Where it gets interesting is when you close the walkthrough and can explain what happened.

**If you’re curious about security operations** · Beginner · Free guest access<br>
[KC7 KQL 101](https://kc7cyber.com/module/kql-101-an-introduction-to-kusto-query-language) lets you work with simulated logs. It’s a good way to find out if you actually enjoy piecing together what happened.

**If you’re usually the one your family calls** · Beginner · Free reading<br>
[FTC Consumer Alerts](https://consumer.ftc.gov/consumer-alerts) gives you a plain-English explanation you can send someone when they ask, “Is this a scam?”

<a id="-about-the-author"></a>

## What I actually use

I keep my news feeds in a Feedly folder called `ITSec`. [Darknet Diaries](https://darknetdiaries.com) helped me see cybersecurity as a career when I was already in IT. For what’s happening this week, I’d start with [Risky Business](https://risky.biz).

You don’t need to follow everything here. One source you enjoy and keep coming back to is a good start.

> **A quick heads-up about public scanners.** A submission can be [visible to other people](https://docs.urlscan.io/pages/visibility). Keep private files, internal URLs and password reset links out of them. Use your organization’s reporting channel for work incidents. Only test systems you own or have explicit permission to assess.

<details>
<summary><strong>Original tool tables and community links</strong></summary>

<a id="-recon--osint"></a>

## 🕵️ Recon & OSINT

Mapping attack surface, harvesting intel, and finding what's exposed before anyone else does.

| Resource | What it does |
| --- | --- |
| **[Shodan](https://www.shodan.io)** | Search engine for internet-connected devices and exposed services. |
| **[Censys legacy search notice](https://censys.com/blog/legacy-search-deprecation/)** | The vendor explains the retirement of its old search service. |
| **[crt.sh](https://crt.sh)** | Certificate transparency search to uncover subdomains. |
| **[DNSdumpster](https://dnsdumpster.com)** | Free DNS recon and subdomain mapping. |
| **[ViewDNS.info](https://viewdns.info)** | Bundle of DNS, WHOIS, and reverse-IP lookup tools. |
| **[theHarvester](https://github.com/laramies/theHarvester)** | Emails, subdomains, and names from public sources. |
| **[OSINT Framework](https://osintframework.com)** | Categorized directory of OSINT tools for any lead. |
| **[Hunter](https://hunter.io)** | Find and verify professional email addresses. |
| **[Wappalyzer](https://www.wappalyzer.com)** | Fingerprint the tech stack behind any website. |
| **[Wayback Machine](https://archive.org/web)** | Historical snapshots of pages and deleted content. |
| **[Google Hacking DB](https://www.exploit-db.com/google-hacking-database)** | Dorks that surface exposed files and portals. |
| **[awesome-shodan-queries](https://github.com/jakejarvis/awesome-shodan-queries)** | Curated Shodan searches worth bookmarking. |

<div align="right"><sub><a href="#readme-top">↑ back to top</a></sub></div>

## 💥 Exploitation & Pentest

Payloads, wordlists, and the cheat sheets I reach for mid-engagement.

| Resource | What it does |
| --- | --- |
| **[HackTricks](https://book.hacktricks.xyz)** | The offensive-security bible, methodology for everything. |
| **[PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings)** | Payloads and bypasses for every vuln class. |
| **[SecLists](https://github.com/danielmiessler/SecLists)** | The security tester's collection of wordlists. |
| **[GTFOBins](https://gtfobins.github.io)** | Unix binaries abused to bypass local restrictions. |
| **[LOLBAS](https://lolbas-project.github.io)** | Living-off-the-land binaries and scripts for Windows. |
| **[Exploit-DB](https://www.exploit-db.com)** | Archive of public exploits and vulnerable software. |
| **[Rapid7 Vuln & Exploit DB](https://www.rapid7.com/db)** | Searchable vulnerability and exploit database. |
| **[AMSI.fail](https://amsi.fail)** | Generates AMSI bypasses for testing detections. |

<div align="right"><sub><a href="#readme-top">↑ back to top</a></sub></div>

## 🪜 Windows Privilege Escalation

Enumerate, suggest, and climb on Windows targets.

| Resource | What it does |
| --- | --- |
| **[winPEAS (PEASS-ng)](https://github.com/carlospolop/PEASS-ng/tree/master/winPEAS)** | Automated Windows privesc enumeration. |
| **[PrivescCheck](https://github.com/itm4n/PrivescCheck)** | Lightweight PowerShell privesc checks. |
| **[Priv2Admin](https://github.com/gtworek/Priv2Admin)** | Abuse paths for Windows privileges. |
| **[wesng](https://github.com/bitsadmin/wesng)** | Windows Exploit Suggester, Next Generation. |

<div align="right"><sub><a href="#readme-top">↑ back to top</a></sub></div>

## 🦠 Malware & Analysis

> Keep confidential files, credentials and private links out of public services.

Detonate, inspect, and verify the unknown.

| Resource | What it does |
| --- | --- |
| **[VirusTotal](https://www.virustotal.com)** | Multi-engine file and URL reputation. |
| **[ANY.RUN](https://app.any.run)** | Interactive online malware sandbox. |
| **[Hybrid Analysis](https://www.hybrid-analysis.com)** | Automated analysis powered by Falcon Sandbox. |
| **[Talos File Reputation](https://talosintelligence.com/talos_file_reputation)** | Cisco Talos hash and file lookup. |
| **[CrackStation](https://crackstation.net)** | Fast lookup for unsalted password hashes. |
| **[Compiler Explorer](https://godbolt.org)** | Inspect what compilers emit, great for RE. |

<div align="right"><sub><a href="#readme-top">↑ back to top</a></sub></div>

<a id="-learn--practice"></a>

## Learn and practice

[Practice platforms](PRACTICE.md) · [KC7 log exercise](https://kc7cyber.com/module/kql-101-an-introduction-to-kusto-query-language) · [Portfolio projects](PROJECTS.md)

<a id="-news--community"></a>

## News and community

[News and podcasts](NEWS.md) · [Local events](CAREERS.md) · [infosec.exchange](https://infosec.exchange) · [NIST standards](FRAMEWORKS.md)

</details>

## Suggest a bookmark

[Suggest a resource](https://github.com/scottalt/senior-securityengineer-cybersecuritybookmarks/issues/new?template=suggest-bookmark.yml) · [Report a broken or outdated link](https://github.com/scottalt/senior-securityengineer-cybersecuritybookmarks/issues/new?template=report-bookmark.yml)

Issues are public. Leave out private URLs, credentials and workplace details. Pull requests are welcome. Tell me who it helps, when you’d reach for it and whether it needs an account or costs money. Link to the original source. If you’re changing a news source, check [the feed list](feeds.opml) too.

Run `python3 scripts/check_bookmarks.py` to check local links, duplicate entries within tables and the feed file. Edit the guides and run `python3 scripts/export_bookmarks.py` to refresh `ALL.md` and the browser imports. Run `python3 scripts/reports.py` to update the changes since the December 18 snapshot. The [full index](ALL.md) shows the last link check per section. See the [December 18 link review](docs/link-review.md) for the follow-up on blocked requests and retired pages. A successful request only means the server responded. Redirects, blocked requests and failures need review before anyone replaces a link.

Run `python3 scripts/check_public.py > health.json` to check public URLs and RSS or Atom feeds. Review the report, then run `python3 scripts/check_public.py --record health.json` and rebuild the exports. Only the per-section summaries in `reviews.json` belong in Git. A guide edit invalidates its previous check automatically.

[Website](https://scottaltiparmak.com) · [Instagram](https://www.instagram.com/scottaltiparmak/) · [LinkedIn](https://linkedin.com/in/scottaltiparmak) · [MIT license](LICENSE) · [Back to top](#readme-top)
