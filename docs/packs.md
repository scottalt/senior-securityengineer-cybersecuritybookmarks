# Smaller collections

[All bookmarks](../ALL.md) | [Browse by task](../README.md#find-what-you-need)

[Cybersecurity basics](#pack-beginner) · [Security engineering](#pack-engineering) · [SOC and detection engineering](#pack-soc) · [Cloud security](#pack-cloud) · [Student field guide](#pack-student) · [Free reading without a sign-in](#pack-free) · [Personal security](#pack-personal)

<a id="pack-beginner"></a>

## Cybersecurity basics

Some labs require an account or a subscription. Only practice where you have permission.

### Learn by doing

- [TryHackMe](https://tryhackme.com)
- [KC7 KQL 101](https://kc7cyber.com/module/kql-101-an-introduction-to-kusto-query-language)
- [Microsoft KQL tutorial](https://learn.microsoft.com/en-us/kusto/query/tutorials/learn-common-operators)
- [Microsoft Sentinel fundamentals](https://learn.microsoft.com/en-us/training/modules/describe-security-capabilities-of-azure-sentinel/)

### Find your next role

- [CyberSeek](https://www.cyberseek.org/pathway.html)
- [Scott's resume templates](https://scottaltiparmak.com/resume-templates)
- [NIST NICE Framework](https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center)
- [Meetup](https://www.meetup.com/)
- [ISC2 chapters](https://www.isc2.org/chapters)

### Listen and read

- [Darknet Diaries](https://darknetdiaries.com)
- [Risky Business](https://risky.biz)
- [Security Now](https://twit.tv/shows/security-now)

[Back to collections](#smaller-collections)

<a id="pack-engineering"></a>

## Security engineering

Use approved accounts and test data. Some features require paid licenses.

### Cloud and identity

- [Microsoft Entra roles](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/best-practices)
- [Conditional Access report-only mode](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only)
- [AWS IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Google Cloud IAM](https://cloud.google.com/iam/docs/using-iam-securely)
- [GitHub Actions OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)

### Logging and detection

- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [Microsoft Entra sign-in logs](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)
- [AWS CloudTrail event fields](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html)
- [Google Cloud Audit Logs](https://cloud.google.com/logging/docs/audit)
- [Elastic Common Schema](https://www.elastic.co/docs/reference/ecs)

### Application security

- [GitHub push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection)
- [OWASP authorization guide](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [Supabase row level security](https://supabase.com/docs/guides/database/postgres/row-level-security)
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [NIST Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)

### Response and recovery

- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [Microsoft phishing playbook](https://learn.microsoft.com/en-us/security/operations/incident-response-playbook-phishing)
- [NIST recovery guide](https://csrc.nist.gov/pubs/sp/800/184/final)
- [AWS Backup restore testing](https://docs.aws.amazon.com/aws-backup/latest/devguide/restore-testing.html)
- [Google SRE postmortems](https://sre.google/sre-book/postmortem-culture/)

[Back to collections](#smaller-collections)

<a id="pack-soc"></a>

## SOC and detection engineering

Live logs require authorized access. Sentinel features may incur costs.

### Understand the event

- [Microsoft Entra sign-in logs](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)
- [AWS CloudTrail event fields](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html)
- [Google Cloud Audit Logs](https://cloud.google.com/logging/docs/audit)

### Review detection quality

- [MITRE D3FEND](https://d3fend.mitre.org/)
- [Sentinel rule simulation](https://learn.microsoft.com/en-us/azure/sentinel/detect-threats-custom)
- [Sentinel rule health](https://learn.microsoft.com/en-us/azure/sentinel/monitor-optimize-analytics-rule-execution)
- [Sentinel false positives](https://learn.microsoft.com/en-us/azure/sentinel/false-positives)

### Hand off an incident

- [Microsoft phishing playbook](https://learn.microsoft.com/en-us/security/operations/incident-response-playbook-phishing)
- [Google SRE incident roles](https://sre.google/sre-book/managing-incidents/)
- [Atlassian communication templates](https://www.atlassian.com/incident-management/incident-communication/templates)
- [Google SRE postmortems](https://sre.google/sre-book/postmortem-culture/)

[Back to collections](#smaller-collections)

<a id="pack-cloud"></a>

## Cloud security

Changes require authorized access. Some features require a paid plan.

### Microsoft Entra

- [Microsoft Entra roles](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/best-practices)
- [Microsoft Entra PIM](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure)
- [Conditional Access report-only mode](https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only)
- [Microsoft Entra access reviews](https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview)
- [Enterprise application ownership](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/overview-assign-app-owners)

### AWS

- [AWS IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [AWS IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html)
- [AWS IAM credential reports](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html)
- [AWS recovery validation](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html)

### Google Cloud

- [Google Cloud IAM](https://cloud.google.com/iam/docs/using-iam-securely)
- [Google Cloud service accounts](https://cloud.google.com/iam/docs/best-practices-service-accounts)
- [Google Cloud Audit Logs](https://cloud.google.com/logging/docs/audit)

### Deployment identity

- [GitHub Actions OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)

[Back to collections](#smaller-collections)

<a id="pack-student"></a>

## Student field guide

KC7 offers guest access. Event costs and registration requirements vary.

### Understand the basics

- [MDN on how the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)
- [Cloudflare’s DNS introduction](https://www.cloudflare.com/learning/dns/what-is-dns/)
- [MIT’s Missing Semester](https://missing.csail.mit.edu/)
- [Pro Git on version control](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control)

### Make sense of a sign-in

- [Microsoft Entra sign-in logs](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)
- [Microsoft KQL tutorial](https://learn.microsoft.com/en-us/kusto/query/tutorials/learn-common-operators)
- [KC7](https://kc7cyber.com/module/kql-101-an-introduction-to-kusto-query-language)

### Find a community

- [OWASP chapters](https://owasp.org/chapters/)
- [Security BSides](https://bsides.org/)
- [ISC2 volunteering](https://www.isc2.org/volunteer)

### Describe your work

- [CyberSeek](https://www.cyberseek.org/pathway.html)
- [Scott's resume templates](https://scottaltiparmak.com/resume-templates)

[Back to collections](#smaller-collections)

<a id="pack-free"></a>

## Free reading without a sign-in

These pages were readable without signing in on December 18, 2026. Some services they describe cost money.

### How computers communicate

- [MDN on how the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)
- [Cloudflare’s DNS introduction](https://www.cloudflare.com/learning/dns/what-is-dns/)
- [MIT’s Missing Semester](https://missing.csail.mit.edu/)
- [Pro Git on version control](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control)
- [The Python tutorial](https://docs.python.org/3/tutorial/)

### What email authentication proves

- [Gmail authentication checks](https://support.google.com/mail/answer/180707?hl=en)
- [Microsoft 365 email authentication](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-about)

### Who has access

- [OWASP authorization guide](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

### How teams recover

- [Google SRE incident roles](https://sre.google/sre-book/managing-incidents/)
- [NIST recovery guide](https://csrc.nist.gov/pubs/sp/800/184/final)
- [Google SRE postmortems](https://sre.google/sre-book/postmortem-culture/)

[Back to collections](#smaller-collections)

<a id="pack-personal"></a>

## Personal security

Some recovery services require an account. Fraud resources are US-specific.

### Secure your accounts

- [Google Security Checkup](https://myaccount.google.com/security-checkup)
- [Passkeys](https://fidoalliance.org/passkeys/)
- [2FA Directory](https://2fa.directory/)
- [Bitwarden](https://bitwarden.com)
- [2FAS](https://2fas.com)

### Scams and recovery

- [FTC Consumer Alerts](https://consumer.ftc.gov/consumer-alerts)
- [Have I Been Pwned](https://haveibeenpwned.com)
- [FTC account recovery guide](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account)

### Privacy

- [Global Privacy Control](https://globalprivacycontrol.org/)
- [Google Results About You](https://myactivity.google.com/results-about-you)
- [Privacy Guides](https://www.privacyguides.org)

### Fraud and identity theft (US)

- [FTC Report Fraud](https://reportfraud.ftc.gov)
- [Credit freeze](https://www.usa.gov/credit-freeze)
- [IdentityTheft.gov](https://www.identitytheft.gov)

[Back to collections](#smaller-collections)

[Import bookmarks into your browser](import.md)
