# vendor-os-version-check

## The problem
Firewalls and routers run specific OS versions, and vendors publish known
issues against those versions. Checking a fleet by hand — device by device,
advisory by advisory — is slow, repetitive, and easy to let slide.

## What this does
An automation process, built using Claude, that:
1. Takes the current OS version running on each firewall and router in scope
2. Checks each version against the known issues the vendor has published
   for that version
3. Produces a report of which devices are running versions with known
   issues, so remediation can be prioritized

## Why I built it
Known-issue checking is exactly the kind of high-volume, detail-heavy work
that gets deferred in a busy operation — and exactly the kind an AI-assisted
process handles well, as long as an engineer reviews the output.

## Notes
- Read-only by design: the process checks and reports; it does not change
  device configurations.
- All examples in this repo are sanitized. No employer data, no production
  device names or addresses.

(Code to be added by Marcio — the README-only repo is intentional for now. Do NOT write or add any code files.)
