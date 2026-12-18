# Vulnerability Management & Patching

[All bookmarks](README.md)

**Which fix needs to go out tonight?**

I’d start by checking whether we run the affected version, where it’s deployed and what depends on it. A severity score can’t tell you any of that.

| Resource | What it helps with | Access |
| --- | --- | --- |
| [FIRST CVSS 4.0 user guide](https://www.first.org/cvss/v4.0/user-guide) | Read the factors behind a severity score before using it to set a deadline. | Free guide |
| [FIRST EPSS](https://www.first.org/epss/) | Understand the estimated probability of exploitation in the wild over the next 30 days. That estimate applies to a vulnerability, not your particular system. | Free reference |
| [NIST enterprise patch management](https://csrc.nist.gov/pubs/sp/800/40/r4/final) | Agree on responsibilities for routine updates, emergency changes and exceptions. | Free guide |
| [Ubuntu Security Notices](https://ubuntu.com/security/notices) | Check whether the fix applies to your Ubuntu release and which package version contains it. | Free reference |
| [Windows release health](https://learn.microsoft.com/en-us/windows/release-health/) | Look up known issues that could affect a rollout and the status of any resolutions. | Free reference |

Compare the vendor notice with the [known exploited vulnerabilities catalog in the news guide](NEWS.md). Then come back after the rollout. Did the affected machines actually get the fix? Who’s following up on the ones that didn’t?
