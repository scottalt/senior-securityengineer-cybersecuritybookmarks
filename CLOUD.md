# ☁️ Cloud & Identity Security

[All bookmarks](README.md)

**A developer needs admin access for one release. Six months later they still have it. Who was supposed to take it away?**

Start with the identity that has access. Then look at what it can do, how long it needs that access and who can remove it.

**Scott’s picks** · The three labeled entries are where I’d start.

| Resource | Why bookmark it |
| --- | --- |
| **[Microsoft Entra roles](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/best-practices)** · `Free guide` | Review who can assign roles and where a narrower role would do. |
| **[AWS IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)** · `Free guide` | Check where a workload could use a temporary credential instead of a permanent key. |
| **[Microsoft Entra PIM](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure)** | See how someone can activate a role for a few hours instead of keeping it indefinitely. Check licensing first. |
| **[Conditional Access report-only mode](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only)** · `Tenant access for practice` | See who a proposed sign-in policy would affect before enforcing it. |
| **[AWS IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html)** | Find resources shared outside your account or organization. Check whether that sharing was intentional. |
| **[Google Cloud IAM](https://cloud.google.com/iam/docs/using-iam-securely)** | Work out where a permission came from when a project inherits access from a parent folder. |
| **[Google Cloud service accounts](https://cloud.google.com/iam/docs/best-practices-service-accounts)** | Check who can act as a service account as well as what the account can access. |
| **[GitHub Actions OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)** | Understand how a deployment can get short-lived cloud credentials without storing a permanent cloud key in GitHub. |

For an access review, write down the owner, the business reason and when the access should end. If nobody knows the owner, that’s the first thing to resolve.
