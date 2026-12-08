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

## Usage

The checker itself is `check_versions.py` (Python 3, standard library only,
no network calls, read-only):

```bash
python3 check_versions.py \
    --inventory examples/inventory.example.csv \
    --advisories examples/advisories.example.json \
    --out report.md
```

- **Inventory** — a CSV with one row per device:
  `device,vendor,model,os_version` (an optional `site` column is carried through).
- **Advisories** — a JSON list of vendor-published known issues, each naming
  the vendor and the OS versions it affects. In production this file is
  refreshed from the vendors' published advisories for the versions in the fleet.
- **Report** — a Markdown table of the flagged devices, sorted by severity,
  with the advisory ID and the version that fixes it. A sample run is in
  `examples/sample-report.md`.

## Files

- `check_versions.py` — the checker
- `examples/inventory.example.csv` — sample device inventory (fictional devices)
- `examples/advisories.example.json` — sample advisory data (fictional advisories)
- `examples/sample-report.md` — output of a run against the samples

## Companion guide

**[Free & Open-Source Network Monitoring Tools](free-network-monitoring-tools.md)** — a curated field guide to 14 free monitoring tools (Zabbix, LibreNMS, Nagios Core, Prometheus, Grafana, Zeek, and more), with licenses, links, and field notes.
