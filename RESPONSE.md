# 🧯 Incident Response & Recovery

[All bookmarks](README.md)

**An account is back online. Who checked that the problem is actually over?**

A password reset can leave a lot of questions unanswered. If the user granted an app access to their mailbox, someone needs to review that grant too. Follow your organization’s incident process.

**Scott’s picks** · The three labeled entries are where I’d start.

| Resource | Why bookmark it |
| --- | --- |
| **[NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)** · `Planning guide` | Use this to review who makes decisions before, during and after an incident. |
| **[FTC breach response guide](https://www.ftc.gov/business-guidance/resources/data-breach-response-guide-business)** | A US business guide to securing systems and working out who needs to be notified. |
| **[UK NCSC incident management](https://www.ncsc.gov.uk/collection/incident-management)** | Check who takes the lead and how the team will communicate if normal channels are down. |
| **[Microsoft phishing playbook](https://learn.microsoft.com/en-us/security/operations/incident-response-playbook-phishing)** · `Microsoft 365` | Trace a reported message across Microsoft 365 and work out who else received it. |
| **[Microsoft compromised application playbook](https://learn.microsoft.com/en-us/security/operations/incident-response-playbook-compromised-malicious-app)** | Review unexpected app permissions with an authorized tenant administrator. |
| **[NIST recovery guide](https://csrc.nist.gov/pubs/sp/800/184/final)** | Decide which services have to come back first and how you’ll test recovery. |
| **[AWS Backup restore testing](https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing.html)** | Check whether a backup can be restored and plan how to validate the restored data. |
| **[Google SRE postmortems](https://sre.google/sre-book/postmortem-culture/)** · `Free chapter` | See how to turn a timeline into follow-up work without blaming the person who reported the problem. |

## Rehearse the handoff

Try this at a tabletop exercise. The team has restored email, but nobody can send a message outside the company. Who can call the service recovered, and how are you updating customers in the meantime?

| Resource | Why bookmark it |
| --- | --- |
| **[NIST exercise guide](https://csrc.nist.gov/pubs/sp/800/84/final)** | An older planning reference for setting an exercise objective, assigning roles and reviewing the result. |
| **[Google SRE incident roles](https://sre.google/sre-book/managing-incidents/)** | Separate the person coordinating the incident from the people restoring service and sharing updates. |
| **[Atlassian communication templates](https://www.atlassian.com/incident-management/incident-communication/templates)** | Adapt a status update to explain what people can still do and when they’ll hear from you again. |
| **[AWS recovery validation](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html)** | Check that the restored data is usable and record how long recovery actually took. |

A useful handoff separates what’s confirmed, what’s still unknown and who will verify the next step. For examples of evidence, see [Detection Engineering & SOC](DETECTION.md).
