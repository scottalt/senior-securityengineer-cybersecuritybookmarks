# Security Architecture & Threat Modeling

[All bookmarks](README.md)

**A customer uploads a document. Who else gets a copy?**

Maybe the file lives in private storage. What about the preview in the support portal or the attachment in a notification? I’d want to see where the document goes before deciding who needs access.

| Resource | What it helps with | Access |
| --- | --- | --- |
| [C4 system context diagram](https://c4model.com/diagrams/system-context) | Show the people and external systems that interact with your application on one page. | Free guide |
| [OWASP threat modeling](https://community.owasp.org/Threat_Modeling) | Turn a design discussion into a short list of things that could go wrong and how you’ll address them. | Free guide |
| [Azure security design principles](https://learn.microsoft.com/en-us/azure/well-architected/security/principles) | Review how much damage a single failed control could allow. | Free guide |
| [AWS Well-Architected security pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html) | Check how a design handles identity, data protection and incident response. | Free guide |
| [NIST Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) | Question assumptions about access based on where a request came from. | Free publication |

A diagram earns its place when someone can point to a line and ask, “Why does that service need the entire document?” Sometimes the answer is that a reference number would do.
