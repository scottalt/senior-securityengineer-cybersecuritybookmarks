# 📊 Detection Engineering & SOC

[All bookmarks](README.md)

**Before you write a detection, check whether you even log the event you care about.**

Say someone reports a sign-in they don’t recognize. You need to know what the service recorded, which account it was and whether the sign-in succeeded.

**Scott’s picks** · The three labeled entries are where I’d start.

| Resource | Why bookmark it |
| --- | --- |
| **[OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)** | Decide what belongs in a log and what should stay out, including passwords and tokens. |
| **[Microsoft Sentinel fundamentals](https://learn.microsoft.com/en-us/training/modules/describe-security-capabilities-of-azure-sentinel/)** · `Introductory lesson` | See how data from different sources becomes an incident an analyst can investigate. |
| **[Microsoft Entra sign-in logs](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)** · `Admin reference` | Separate a user signing in from an app acting in the background. |
| **[AWS CloudTrail event fields](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html)** | Look up the difference between the identity making a request and the account that received it. |
| **[Google Cloud Audit Logs](https://cloud.google.com/logging/docs/audit)** | Check which actions generate logs by default and which need additional configuration. |
| **[Microsoft KQL tutorial](https://learn.microsoft.com/en-us/kusto/query/tutorials/learn-common-operators)** · `Query tutorial` | Practice filtering a sample table and counting events by category. |
| **[Elastic Common Schema](https://www.elastic.co/docs/reference/ecs)** | Look up the field names Elastic uses for users, hosts and event outcomes. |
| **[Open Cybersecurity Schema Framework](https://schema.ocsf.io/)** | Compare how different products can describe the same kind of event. |

## Did the rule get better?

A rule that stopped firing might be working perfectly. It might also have stopped running. Before celebrating a quieter queue, check the last successful run and whether the events still arrive.

| Resource | Why bookmark it |
| --- | --- |
| **[MITRE D3FEND](https://d3fend.mitre.org/)** | Identify the defensive technique you expect the alert to support. |
| **[Sentinel rule simulation](https://learn.microsoft.com/en-us/azure/sentinel/detect-threats-custom)** | Compare the rule against historical events before you change it. Include a known example you still expect to catch. |
| **[Sentinel rule health](https://learn.microsoft.com/en-us/azure/sentinel/monitor-optimize-analytics-rule-execution)** | Look for execution failures and delays that could explain the gap. |
| **[Sentinel false positives](https://learn.microsoft.com/en-us/azure/sentinel/false-positives)** | Review a recurring benign alert with an analyst. Document why any exception exists and when to revisit it. |

Practice on [KC7](https://kc7cyber.com/module/kql-101-an-introduction-to-kusto-query-language). Write a short handoff explaining what the logs confirm, what you still don’t know and what you’d check next.
