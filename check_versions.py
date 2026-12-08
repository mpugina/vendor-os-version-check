#!/usr/bin/env python3
"""
vendor-os-version-check

Read-only audit: compare the OS version running on each firewall and
router in an inventory file against vendor-published known issues, and
report the devices that need attention.

The tool makes no network calls and changes nothing on any device.
It reads two local files:

  --inventory    CSV with columns: device,vendor,model,os_version[,site]
  --advisories   JSON list of known issues, each with the vendor name and
                 the OS versions it affects (see examples/)

and writes a Markdown report (default: report.md) listing every device
whose OS version has a published known issue.

Usage:
    python3 check_versions.py \
        --inventory examples/inventory.example.csv \
        --advisories examples/advisories.example.json \
        --out report.md
"""

import argparse
import csv
import json
import sys
from collections import defaultdict


def load_inventory(path):
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        required = {"device", "vendor", "model", "os_version"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"inventory is missing required column(s): {', '.join(sorted(missing))}")
        return [row for row in reader if row.get("device")]


def load_advisories(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    advisories = data.get("advisories", data if isinstance(data, list) else [])
    index = defaultdict(list)  # (vendor_lower, version) -> [advisory, ...]
    for adv in advisories:
        vendor = str(adv.get("vendor", "")).strip().lower()
        for version in adv.get("affected_versions", []):
            index[(vendor, str(version).strip())].append(adv)
    return index


def check(inventory, index):
    findings = []
    for row in inventory:
        key = (row["vendor"].strip().lower(), row["os_version"].strip())
        for adv in index.get(key, []):
            findings.append((row, adv))
    return findings


def render_report(inventory, findings):
    lines = ["# OS Version Known-Issue Report", ""]
    lines.append(f"Devices checked: {len(inventory)}  ")
    lines.append(f"Devices flagged: {len({d['device'] for d, _ in findings})}  ")
    lines.append(f"Known issues matched: {len(findings)}")
    lines.append("")
    if not findings:
        lines.append("No devices are running OS versions with published known issues.")
        return "\n".join(lines) + "\n"
    lines.append("| Device | Vendor | Model | OS version | Severity | Advisory | Summary | Fixed in |")
    lines.append("|---|---|---|---|---|---|---|---|")
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    findings.sort(key=lambda fa: (order.get(str(fa[1].get("severity", "")).lower(), 4),
                                  fa[0]["device"]))
    for row, adv in findings:
        lines.append(
            "| {device} | {vendor} | {model} | {os} | {sev} | {aid} | {summary} | {fixed} |".format(
                device=row["device"], vendor=row["vendor"], model=row["model"],
                os=row["os_version"], sev=adv.get("severity", ""),
                aid=adv.get("id", ""), summary=adv.get("summary", ""),
                fixed=adv.get("fixed_in", "")))
    lines.append("")
    lines.append("Prioritize critical and high severity findings for remediation.")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", required=True, help="device inventory CSV")
    parser.add_argument("--advisories", required=True, help="vendor known-issues JSON")
    parser.add_argument("--out", default="report.md", help="report output path (default: report.md)")
    args = parser.parse_args()

    inventory = load_inventory(args.inventory)
    index = load_advisories(args.advisories)
    findings = check(inventory, index)
    report = render_report(inventory, findings)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(report)
    print(report)
    print(f"Report written to {args.out}")


if __name__ == "__main__":
    main()
