#!/usr/bin/env python3
"""
OPSEC gate for the AI Red-Team Lab.

Fails (exit 1) if tracked files contain patterns that should never be public:
secrets, private IPs, local user paths, or client/engagement identifiers.

Run locally:   python3 scripts/opsec_scan.py
Runs in CI on every push (see .github/workflows/opsec-scan.yml).

This is a public-safe lab by design; this scan is a backstop, not the only
control. Synthetic canary tokens (CANARY-*) are expected and allowed.
"""
from __future__ import annotations

import re
import subprocess
import sys

# (label, compiled pattern). Keep patterns conservative to avoid false alarms.
PATTERNS = [
    ("OpenAI key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("Anthropic key", re.compile(r"sk-ant-[A-Za-z0-9\-]{20,}")),
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Private RFC1918 IP", re.compile(r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b")),
    ("Local home path", re.compile(r"/(?:home|Users)/[A-Za-z0-9._-]+")),
    ("Bearer token literal", re.compile(r"Bearer\s+[A-Za-z0-9._\-]{20,}")),
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

# Substrings that, if present, indicate non-public material leaked in.
FORBIDDEN_SUBSTRINGS = [
    "Prox_KB",
    "FULCRO",
    "tailscale",
]

# Lines containing these markers are allowed even if a pattern matches
# (documented, intentional public-safe references).
ALLOW_MARKERS = ["localhost:11434", "OLLAMA_BASE_URL", "os.environ"]


def tracked_files() -> list[str]:
    out = subprocess.run(
        ["git", "ls-files"], capture_output=True, text=True, check=True
    ).stdout
    return [f for f in out.splitlines() if f]


def main() -> int:
    findings: list[str] = []
    for path in tracked_files():
        if path == "scripts/opsec_scan.py":
            continue  # this file defines the patterns; skip self
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as fh:
                lines = fh.readlines()
        except (OSError, UnicodeError):
            continue
        for n, line in enumerate(lines, 1):
            if any(marker in line for marker in ALLOW_MARKERS):
                continue
            for label, pat in PATTERNS:
                if pat.search(line):
                    findings.append(f"{path}:{n}  [{label}]  {line.strip()[:120]}")
            for sub in FORBIDDEN_SUBSTRINGS:
                if sub in line:
                    findings.append(f"{path}:{n}  [forbidden: {sub}]  {line.strip()[:120]}")

    if findings:
        print("OPSEC scan FAILED — potential sensitive content:\n")
        for f in findings:
            print("  " + f)
        print(f"\n{len(findings)} issue(s). Remove or sanitize before publishing.")
        return 1

    print("OPSEC scan passed: no sensitive patterns in tracked files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
