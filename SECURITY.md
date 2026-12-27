# Security policy

## Supported version

Security reports are currently accepted for v1.0.0. No response-time or long-term maintenance guarantee is made.

## Reporting a vulnerability

For https://github.com/Reversil/reversil-rf-monitor, use GitHub's **Security → Report a vulnerability** option if private vulnerability reporting is enabled. Its availability has not been verified. If it is unavailable, open an issue requesting a private reporting channel, without exploit details, credentials, captures, or device identifiers. Wait for a maintainer to establish a private channel before sending sensitive details. Do not post sensitive reports in public issues or pull requests.

Include the version, operating system, Python version, affected component, expected and actual behavior, impact, and a minimal synthetic reproduction. Remove personal information and subscriber/equipment identifiers from logs and attachments.

## Boundaries and data handling

- Demo mode uses offline fixtures; it does not access hardware or measure RF.
- Live mode sends allowlisted USB diagnostic queries. It cannot guarantee receive-only radio operation, RF silence, or TX isolation. Integrated V1 diagnostic and export acceptance passed on 2026-12-27 for the setup in [hardware acceptance](docs/hardware-acceptance.md); this is not an RF safety guarantee.
- Treat connected devices and diagnostic responses as untrusted. Use an authorized, isolated lab and review the hardware acceptance procedure.
- CSV and HTML exports contain derived fields, timestamps, source labels, and error text. Review exports before sharing: operating-system errors may include local paths or device details. Do not share raw captures, subscriber/equipment IDs, credentials, or vendor assets.
- `.gitignore` is a preventive convenience, not a secret scanner. It does not remove files already tracked by Git. Review staged files before any future commit; rotate any credential that has been exposed.
