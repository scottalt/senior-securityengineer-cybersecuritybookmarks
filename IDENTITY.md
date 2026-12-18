# Identity & Access Management

[All bookmarks](README.md)

**The person who built the automation just left. Who owns it now?**

Disabling their account might break a job that runs once a month. It could also leave the job running indefinitely under a separate identity nobody’s looking after. I’d want to know which one before their last day.

| Resource | What it helps with | Access |
| --- | --- | --- |
| [Microsoft Entra lifecycle workflows](https://learn.microsoft.com/en-us/entra/id-governance/what-are-lifecycle-workflows) | Map what needs to change when someone joins, moves teams or leaves. | Free guide, licensing applies |
| [Microsoft Entra access reviews](https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview) | Decide who can confirm whether an old permission still makes sense. | Free guide, licensing applies |
| [Enterprise application ownership](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/overview-assign-app-owners) | Distinguish the people who can manage an application from the people who use it. | Free guide, Entra permissions for changes |
| [Entra unused application recommendation](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/recommendation-remove-unused-apps) | Use the preview recommendation as a starting point for an owner conversation. Check for seasonal jobs. | Free guide, tenant access for review |
| [AWS IAM credential reports](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html) | Review credential status for IAM users and understand what the report leaves out. | Free guide, AWS permissions for reports |

A useful handoff names the new owner, explains what the job should do and tells them where they’ll see a failure. Ask who will notice if the job quietly stops running.
