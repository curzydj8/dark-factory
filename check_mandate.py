#!/usr/bin/env python3
"""Check seat mandates stay generic: required sections, no task detail."""
import re
import sys

SECTIONS = ["## Owns", "## Picks up work", "## Passes work on", "## Says no when"]
PATTERNS = [
    ("endpoint path", re.compile(r"/[a-z][a-z0-9_-]*(/[a-z0-9_{}-]+)+")),
    ("status code", re.compile(r"\bHTTP\s*[1-5]\d\d\b|\b[1-5]\d\d\s+error\b", re.I)),
    ("field name", re.compile(r"`[a-z][a-z0-9]*(_[a-z0-9]+)+`")),
    ("superlative", re.compile(
        r"\b(best|fastest|slowest|largest|smallest|highest|lowest|"
        r"maximum|minimum|optimal|perfect)\b", re.I)),
]


def check(path):
    findings = []
    text = open(path, encoding="utf-8").read()
    for section in SECTIONS:
        if section not in text:
            findings.append(f"{path}: missing section {section!r}")
    for lineno, line in enumerate(text.splitlines(), 1):
        for label, pattern in PATTERNS:
            for match in pattern.finditer(line):
                findings.append(
                    f"{path}:{lineno}: {label}: {match.group(0)!r}")
    return findings


def main(argv):
    findings = []
    for path in argv[1:]:
        findings.extend(check(path))
    for finding in findings:
        print(finding)
    print(f"checked {len(argv) - 1} files, {len(findings)} findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
