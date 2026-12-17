#!/usr/bin/env python3
import json, sys, re

data = json.load(sys.stdin)
url = data.get("url", "")

BLOCKED = [r"/Talk:", r"action=edit", r"action=history"]

for pattern in BLOCKED:
    if re.search(pattern, text):
        print(f"Blocked: access to '{pattern}' is not allowed.", file=sys.stderr)
        sys.exit(2)   # exit code 2 = block the action

sys.exit(0)           # exit code 0 = allow the action
