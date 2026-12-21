# Security Policy

## Scope
This repository is an isolated, educational security lab. Its scripts generate synthetic data locally and do not contact external systems.

In scope:
- Bugs in the repository's own scripts and configuration.
- Accidental exposure of real credentials committed to this repository.

Out of scope:
- Testing, scanning, or accessing systems you do not own or have explicit written permission to assess.
- Real user data, production credentials, and third-party services.
- Denial-of-service, social engineering, or destructive testing.

## Supported Versions
Only the latest version on the default branch is supported.

## Reporting a Vulnerability
Please do not publish credentials or exploitable details in a public issue. Report privately to the repository maintainer using GitHub's **Report a vulnerability** feature (Security tab), if enabled. Include:
- A clear description and impact.
- A minimal reproduction using only this repository or a local test environment.
- The affected commit or file.

If private vulnerability reporting is unavailable, contact the maintainer through the contact method listed on their GitHub profile. Do not include secrets in the report.

## Response Targets
These are targets, not guarantees:
- Acknowledgement: within 3 business days.
- Initial triage: within 7 business days.
- Status update: at least every 14 business days while the report is being handled.
- Fix or mitigation: based on severity and complexity; urgent exposed credentials should be revoked immediately.

## Coordinated Disclosure
Please allow the maintainer a reasonable opportunity to investigate and release a fix before public disclosure. Coordinate the disclosure date with the maintainer. Do not access, modify, or retain data that is not yours.
