# Hosting qualification

This public repository contains only credential-free diagnostic code. Never add production code, tokens, .env files, or private configuration.

## Baseline 1.0.0

Use Python 3.12, main.py and requirements.txt. The direct dependencies are pinned to versions observed in the prior hosting tests; transitive dependencies are not locked.

Expected output: version 1.0.0, Python and platform details, three successful SDK imports, and heartbeats every 30 seconds. Stop the process to check graceful termination. No authenticated requests or external API calls are made by the diagnostic.

## Deployment qualification

Use a fresh or backed-up diagnostic instance. Clone the public repository without credentials, initially with automatic updates disabled. Confirm baseline output before testing a separately reviewed version update. Verify the running version after restart and after rollback. Do not connect the production repository or supply credentials.

Host reboot recovery and sustained uptime require separate verification. This baseline does not repeat the earlier network or crash tests.
