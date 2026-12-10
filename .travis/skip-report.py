#!/usr/bin/env python3
"""Print surefire totals and one line per skipped test (with its reason)."""
import glob
import xml.etree.ElementTree as ET

total = failures = errors = skipped = 0
skips = []
for path in sorted(glob.glob("*/target/surefire-reports/TEST-*.xml")):
    root = ET.parse(path).getroot()
    total += int(root.get("tests", 0))
    failures += int(root.get("failures", 0))
    errors += int(root.get("errors", 0))
    skipped += int(root.get("skipped", 0))
    for case in root.iter("testcase"):
        skip = case.find("skipped")
        if skip is not None:
            name = case.get("name") or "(whole class)"
            reason = skip.get("message") or (skip.text or "").strip() or "no message"
            skips.append("%s.%s: %s" % (case.get("classname") or root.get("name"), name, reason))

print("=== Surefire summary: tests=%d passed=%d failures=%d errors=%d skipped=%d ==="
      % (total, total - failures - errors - skipped, failures, errors, skipped))
for line in skips:
    print("SKIPPED " + line)
