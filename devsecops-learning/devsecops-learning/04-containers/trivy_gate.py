"""Fail a build on HIGH or CRITICAL vulnerabilities.

Usage: trivy image --format json -o report.json IMAGE
       python trivy_gate.py report.json
"""
import json
import sys

BLOCK = {"HIGH", "CRITICAL"}


def blocking(report):
    if "SchemaVersion" not in report:
        raise ValueError("not a Trivy JSON report")
    return [
        v
        for result in report.get("Results") or []
        for v in result.get("Vulnerabilities") or []
        if v.get("Severity") in BLOCK
    ]


if __name__ == "__main__":
    with open(sys.argv[1]) as handle:
        found = blocking(json.load(handle))
    for v in found:
        print(v.get("Severity"), v.get("VulnerabilityID"), v.get("PkgName"))
    sys.exit(1 if found else 0)
