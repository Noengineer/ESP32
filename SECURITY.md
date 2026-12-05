# Private configuration

Do not commit passwords, tokens, private keys, receiver MACs, personal IP addresses, personal photos or populated local configuration files. Use the adjacent example headers and keep filled files local. OTA requires a separate password and is disabled for an unconfigured example.

Run `python tools/check_privacy.py` before committing. This is a lightweight pattern check, not a guarantee of absence of secrets. It does not scan other clones, cached GitHub views, account secrets or released firmware binaries.

Old exposed credentials must be revoked or changed if still in use. The owner confirmed that the historical WiFi credentials found during the December 2026 cleanup are no longer used. Never include secret values in an issue, pull request, commit message or scan report.
