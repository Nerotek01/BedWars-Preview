# Security Policy

This policy describes how to report a security vulnerability in this repository.
It applies to all projects maintained by **Nerotek**.

## Supported versions

We support the latest release on the default branch and the most recent tagged
release. Older versions receive fixes only for critical issues.

| Version | Supported |
| --- | --- |
| Latest (default branch) | Yes |
| Previous release | Critical fixes only |
| Older releases | No |

## Reporting a vulnerability

Please **do not** open a public issue or pull request for a security problem.
Report it privately through one of these channels:

- Email: `support@hypeland.org`
- Discord: `https://discord.gg/scUHdBJAmY` (direct message a maintainer)
- GitHub: use **Report a vulnerability** on the **Security** tab of this repository, if it is available.

Please include:

- The affected repository and version or commit hash.
- A clear description of the issue and its impact.
- Steps to reproduce, or a proof of concept.
- Any suggested fix (optional).
- Your contact details so we can follow up.

We acknowledge every report. If you do not hear back, please follow up through a
second channel.

## Response timeline

- Acknowledgement within **72 hours**.
- Triage and severity assessment within **7 days**.
- Fix or mitigation plan within **30 days** for high and critical issues.
- Coordinated disclosure: we agree on a disclosure date with the reporter.
  The default window is **90 days** after a fix is available.

## Scope

In scope:

- Code in this repository.
- Authentication and authorization flaws.
- Remote code execution, injection, cross-site scripting, CSRF, SSRF.
- Sensitive data exposure and secret leakage.
- Dependency vulnerabilities that affect this project.

Out of scope:

- Social engineering and physical attacks.
- Denial of service that needs unrealistic resources.
- Issues in third-party services or upstream dependencies (report them upstream).
- Findings from automated scanners without a demonstrated impact.
- Self-XSS and missing security headers without a working exploit.

## Safe harbor

We will not take legal action against researchers who act in good faith, follow
this policy, avoid privacy violations and data destruction, and give us a
reasonable time to fix the issue before public disclosure.

## Preferred languages

English and Persian (Farsi).

## Acknowledgements

With the reporter's consent, we credit them in the release notes.

## Terms

See `https://www.hypeland.org/terms`.
