# Security Policy

## Purpose and scope
This is an isolated educational security lab. It generates synthetic
authentication/API telemetry and does not connect to production systems,
collect real credentials, or perform live exploitation.

### In scope
- Security defects in this repository's code, configuration, or documentation.
- Accidental exposure of credentials committed to this repository.
- Unsafe handling of generated synthetic data.

### Out of scope
- Third-party services, GitHub infrastructure, and systems not owned or
  explicitly authorized by the maintainer.
- Testing against real users, production APIs, or systems without written
  authorization.
- Denial-of-service, social engineering, physical attacks, and unsubstantiated
  dependency-version reports.

Do not test systems without ownership or explicit permission.

## Reporting a vulnerability
Do not open a public issue for an unremediated vulnerability or publish
exploit details. Use GitHub's **Private vulnerability reporting** feature
(Security → Advisories → Report a vulnerability), if enabled. Otherwise,
contact the repository owner privately through the contact method on their
GitHub profile.

Include a concise impact description, affected file/version/commit,
reproduction steps limited to this repository or an authorized environment,
and suggested mitigation. Do not include real secrets in a report. If a
credential was exposed, revoke or rotate it immediately and identify its
location without reposting its value.

## Response targets

| Activity | Target |
|---|---:|
| Acknowledge report | Within 3 business days |
| Initial triage | Within 5 business days |
| Status update | At least every 10 business days |
| Critical issue fix/mitigation plan | Within 7 calendar days |
| Other confirmed issue fix/mitigation plan | Within 30 calendar days |

These are targets, not guarantees. Complex issues may take longer; the reporter
will be informed of material delays and the next expected update.

## Coordinated disclosure
1. Reporter submits details privately.
2. Maintainer acknowledges and validates the report.
3. Both parties agree on impact, remediation, and a reasonable disclosure date.
4. Maintainer prepares and tests a fix.
5. An advisory or release is published after a fix is available. Reporter
   credit is included only with permission.

Good-faith research conducted within this policy is appreciated.
