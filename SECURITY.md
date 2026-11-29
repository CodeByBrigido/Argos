# Security policy

## What this repository contains

Argos is documentation and one small Python script (`scripts/check_protocol.py`). It contains no application, no server and no credentials.

## Reporting a problem with this repository

If you find something that could mislead or harm users of Argos (for example an agent instruction that could cause an assistant to leak data, write outside the audited project, or act beyond its authorisation), please report it privately:

1. Use GitHub's **Report a vulnerability** option on the repository's **Security** tab, if it is enabled.
2. If it is not enabled, open an issue that says only that you have a security concern, with no technical detail, and a maintainer will arrange a private channel.

Please include which file and which instruction, and what an assistant could do as a result.

## Responsible use of Argos

Argos agents are built for **authorised** review of products you own or have permission to audit.

- Audit only hosts that you own or are explicitly authorised to test.
- Use test accounts and test data. Never use real customers' data.
- Argos performs **passive** security observation only. It does not exploit, brute-force, guess credentials or load-test, and you must not extend it to do so against systems you do not own.
- Keep `audit/private/` out of public repositories. Treat security findings as confidential until fixed.
- Argos reports are triage. They are not a penetration test, a legal opinion or an accessibility certification.

## Handling secrets found during an audit

If an agent finds a live secret, token or personal data, it stops that line of work, records only where it is, and marks the item S0. Rotate or remove the secret yourself. Never paste it into a chat, a report or a pending item.
