# Software Supply Chain Security

[All bookmarks](README.md)

**You reviewed the code. How do you know that’s what shipped?**

Think about everything between a pull request and a release. Your dependencies can change, the build runs somewhere and someone has permission to publish the result.

| Resource | What it helps with | Access |
| --- | --- | --- |
| [GitHub Dependabot alerts](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-alerts) | See what an alert tells you about an affected dependency and an available fix. | Free guide, repository access for alerts |
| [OpenSSF Scorecard](https://openssf.org/projects/scorecard/) | Look at individual project maintenance and security checks before relying on a single score. | Free reference |
| [OpenSSF best practices criteria](https://www.bestpractices.dev/en/criteria/0) | Review how a project handles releases, testing and vulnerability reports. | Free checklist |
| [npm package provenance](https://docs.npmjs.com/generating-provenance-statements/) | Understand how a package can be linked to its source and build environment. | Free guide, publishing requirements apply |
| [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations) | See what evidence connects a build artifact to a particular workflow. | Free guide, plan limits apply |

A build can come from exactly the repository you expected and still contain a bug. Release evidence and code review answer different questions.
