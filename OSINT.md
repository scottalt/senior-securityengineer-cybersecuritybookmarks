<a name="osint-top"></a>

# 🕵️ The OSINT Arsenal

> Every OSINT tool I actually reach for to find almost anything online, from domains and emails to usernames, faces, and phone numbers. Curated by a senior security engineer.

> ⚠️ **For authorized research, journalism, and education only.** Only investigate people and systems you have a lawful basis to look into. You are responsible for how you use these.

**Legend:** entries marked `new` were added beyond my original browser bookmarks. · [← Back to main list](README.md)

**Jump to:**
[🧭 Frameworks](#-frameworks--aggregators) · [🌐 Domains](#-domain-dns--infrastructure) · [📧 Email](#-email--breach-data) · [👤 Usernames](#-username--accounts) · [🔎 People](#-people-search) · [📸 Image](#-image-face--reverse-search) · [📱 Phone](#-phone-numbers) · [🗺️ Geoint](#geoint--maps) · [🦠 Threat Intel](#-threat-intel-malware--dorking)

---

## 🧭 Frameworks & aggregators

Start here. These orchestrate or index everything else.

| Tool | What it does |
| --- | --- |
| **[OSINT Framework](https://osintframework.com)** | Categorized directory of OSINT tools for any lead. |
| **[IntelTechniques](https://inteltechniques.com)** | Michael Bazzell's tools, search engines, and workbooks. |
| **[SpiderFoot](https://github.com/smicallef/spiderfoot)** | Automated recon across 200+ modules. `new` |
| **[Maltego](https://www.maltego.com)** | Link-analysis graphs for entities and relationships. `new` |
| **[Recon-ng](https://github.com/lanmaster53/recon-ng)** | Modular, scriptable reconnaissance framework. `new` |
| **[Synapsint](https://synapsint.com)** | Unified report from many OSINT sources at once. |
| **[OSINT.sh](https://osint.sh)** | All-in-one bundle of quick lookup tools. |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

## 🌐 Domain, DNS & infrastructure

Map what a target owns and exposes.

| Tool | What it does |
| --- | --- |
| **[Shodan](https://www.shodan.io)** | Search engine for internet-connected devices. |
| **[Censys legacy search notice](https://censys.com/blog/legacy-search-deprecation/)** | The vendor explains the retirement of its old search service. |
| **[crt.sh](https://crt.sh)** | Certificate transparency search for subdomains. |
| **[DNSdumpster](https://dnsdumpster.com)** | Free DNS recon and subdomain mapping. |
| **[ViewDNS.info](https://viewdns.info)** | DNS, WHOIS, and reverse-IP lookups in one place. |
| **[SecurityTrails](https://securitytrails.com)** | Historical DNS and IP records. Automated access may be restricted. |
| **[theHarvester](https://github.com/laramies/theHarvester)** | Emails, subdomains, and names from public sources. |
| **[Wappalyzer](https://www.wappalyzer.com)** | Fingerprint the tech stack behind a website. |
| **[Wayback Machine](https://archive.org/web)** | Historical snapshots of pages and deleted content. |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

## 📧 Email & breach data

Tie an address to accounts, and check what's leaked.

| Tool | What it does |
| --- | --- |
| **[Hunter](https://hunter.io)** | Find and verify professional email addresses. |
| **[Have I Been Pwned](https://haveibeenpwned.com)** | Check an email against known breaches. `new` |
| **[DeHashed](https://dehashed.com)** | Search leaked credentials and breach records. |
| **[Intelligence X / Phonebook.cz](https://phonebook.cz)** | Enumerate emails and subdomains for a domain. |
| **[Holehe](https://github.com/megadose/holehe)** | Check which sites an email is registered on. `new` |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

## 👤 Username & accounts

One handle, every platform.

| Tool | What it does |
| --- | --- |
| **[WhatsMyName project archive](https://github.com/WebBreacher/WhatsMyName/blob/main/README.md#the-project-has-closed)** | The maintainers closed the original project. This is their archive. |
| **[Sherlock](https://github.com/sherlock-project/sherlock)** | Hunt usernames across social networks. `new` |
| **[Maigret](https://github.com/soxoj/maigret)** | Profile a username and pull page details. `new` |
| **[Instant Username Search](https://instantusername.com)** | Fast availability check across platforms. |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

## 🔎 People search

Public records and identity aggregation.

| Tool | What it does |
| --- | --- |
| **[Social Catfish](https://socialcatfish.com)** | Verify identities and reverse-search profiles. |
| **[Spokeo](https://www.spokeo.com)** | People search across public records and social. `new` |
| **[That'sThem](https://thatsthem.com)** | Free reverse lookups by name, email, phone, IP. `new` |
| **[FamilyTreeNow](https://www.familytreenow.com)** | Genealogy and public records. The site may require a human verification step. |
| **[Search People Free](https://www.searchpeoplefree.com)** | Free people and contact lookups. |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

## 📸 Image, face & reverse search

Find where a photo or face appears.

| Tool | What it does |
| --- | --- |
| **[Yandex Images](https://yandex.com/images)** | Strongest general reverse-image search. `new` |
| **[PimEyes](https://pimeyes.com)** | Face-recognition search across the web. `new` |
| **[FaceCheck.id](https://facecheck.id)** | Reverse face search engine. |
| **[TinEye](https://tineye.com)** | Reverse-image search with match history. `new` |
| **[ExifTool](https://exiftool.org)** | Read metadata and geotags from media. `new` |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

## 📱 Phone numbers

| Tool | What it does |
| --- | --- |
| **[PhoneInfoga](https://github.com/sundowndev/phoneinfoga)** | Scan and footprint phone numbers. `new` |
| **[Truecaller](https://www.truecaller.com)** | Caller ID and number-to-name lookup. `new` |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

<a id="geoint--maps"></a>

## 🗺️ Geoint & maps

Place a photo, track movement, map the physical world.

| Tool | What it does |
| --- | --- |
| **[Google Earth Pro](https://earth.google.com)** | Historical imagery, measurement, 3D terrain. `new` |
| **[Snap Map](https://map.snapchat.com)** | Public Snapchat activity by location. |
| **[Mapillary](https://www.mapillary.com)** | Crowdsourced street-level imagery. `new` |
| **[WiGLE](https://wigle.net)** | Wi-Fi network geolocation database. `new` |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

## 🦠 Threat intel, malware & dorking

> **Before using a public scanner**, leave out private files, internal URLs, password reset links and anything containing a sign-in token. Submissions may be [visible to others](https://docs.urlscan.io/pages/visibility). At work, use your approved reporting channel.

| Tool | What it does |
| --- | --- |
| **[VirusTotal](https://www.virustotal.com)** | Multi-engine file, URL, and domain reputation. |
| **[URLScan.io](https://urlscan.io)** | Inspect a public URL. Check scan visibility first. `new` |
| **[Google Hacking DB](https://www.exploit-db.com/google-hacking-database)** | Dorks that surface exposed files and portals. |
| **[awesome-shodan-queries](https://github.com/jakejarvis/awesome-shodan-queries)** | Curated Shodan searches worth bookmarking. |
| **[Threat Intelligence Platform](https://threatintelligenceplatform.com)** | Combined threat and infrastructure intel. |

<div align="right"><sub><a href="#osint-top">↑ back to top</a></sub></div>

---

<div align="center">
  <sub>Part of <a href="README.md">A Security Engineer's Actual Bookmarks</a> · Built by <a href="https://scottaltiparmak.com">Scott Altiparmak</a> · ⭐ Star the repo if it helped</sub>
</div>
