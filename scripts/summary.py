#!/usr/bin/env python3
"""Turn a Clair JSON vulnerability report into a readable summary."""
import json
import sys
from collections import Counter

ORDER = ["Critical", "High", "Medium", "Low", "Negligible", "Unknown"]


def findings(report):
    if not report:
        sys.exit("ERROR: Clair returned an empty report (null). The scan failed; check the Clair logs.")
    packages = report.get("packages") or {}

    vulns = report.get("vulnerabilities") or {}
    rows = set()
    for pkg_id, vuln_ids in (report.get("package_vulnerabilities") or {}).items():
        pkg = packages.get(pkg_id, {})
        for vid in vuln_ids:
            v = vulns.get(vid, {})
            sev = v.get("normalized_severity") or "Unknown"
            rows.add((sev, v.get("name", vid).split()[0], pkg.get("name", "-"),
                      pkg.get("version", "-"), v.get("fixed_in_version") or "-"))
    rank = {s: i for i, s in enumerate(ORDER)}
    return sorted(rows, key=lambda r: (rank.get(r[0], len(ORDER)), r[2], r[1]))


def main(src, dst):
    with open(src) as f:
        rows = findings(json.load(f))
    count = Counter(r[0] for r in rows)
    fixable = sum(r[4] != "-" for r in rows)

    lines = [f"# Clair scan: {src}", "", f"Total findings: {len(rows)} (fixable: {fixable})", "",
             "| Severity | Count |", "|---|---|"]
    lines += [f"| {s} | {count[s]} |" for s in ORDER if count[s]]
    print("\n".join(lines))

    lines += ["", "| Severity | Vulnerability | Package | Installed | Fixed in |", "|---|---|---|---|---|"]
    lines += ["| " + " | ".join(c.replace("|", "/") for c in r) + " |" for r in rows]
    with open(dst, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"\nFull report: {dst}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
