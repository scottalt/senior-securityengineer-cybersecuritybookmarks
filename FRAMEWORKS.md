# 📐 Security Engineering Standards & Frameworks

[All bookmarks](README.md)

**If you inherited a small company’s IT tomorrow, what would you fix first?**

I’d start with CIS IG1. If the next question is how to show management what’s missing, use the NIST profiles. The rest depends on the decision you’re making.

**Scott’s picks** · The three labeled entries are where I’d start.

| Resource | Why bookmark it |
| --- | --- |
| **[CIS Controls IG1](https://www.cisecurity.org/controls/implementation-groups/ig1)** · `Baseline` | Start with the baseline safeguards and identify one gap you can actually close. |
| **[NIST CSF profiles](https://www.nist.gov/cyberframework/profiles)** · `Planning guide` | Compare how things work today with where you want to be. Give each gap an owner. |
| **[NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)** | Look up a specific security or privacy control when you need more detail than a baseline provides. |
| **[CSA Cloud Controls Matrix](https://cloudsecurityalliance.org/research/cloud-controls-matrix)** | Work out which cloud controls you own and which your provider handles. Downloads may require registration. |
| **[NIST Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)** | Identify where a security check belongs in your development and release process. |
| **[OWASP SAMM](https://owaspsamm.org/model/)** | Compare how consistently different teams perform software security work. |
| **[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)** · `Application standard` | Give developers and reviewers a specific application requirement they can test. |
| **[NIST digital identity guidelines](https://pages.nist.gov/800-63-4/sp800-63b.html)** | Check the requirements for authenticators and account recovery when reviewing an identity policy. |

“We have backups” is a claim. A dated restore test showing what came back, what failed and who owns the fix gives you evidence. See [Incident Response & Recovery](RESPONSE.md).
