#!/usr/bin/env python3
"""Verify immutable source identities using only local checkout files."""
import hashlib
import json
import sys
from pathlib import Path

manifest_path = Path(sys.argv[1])
root = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parents[1]
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
failures = []
for item in manifest["sources"]:
    local_path = item.get("local_path")
    if not local_path:
        raise SystemExit("GAP: source identity entry has no local_path")
    source = root / local_path
    if not source.is_file():
        failures.append(str(local_path) + " (missing)")
        print(f"FAIL {local_path}: local file missing")
        continue
    data = source.read_bytes()
    sha256 = hashlib.sha256(data).hexdigest()
    git_blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    ok = sha256 == item["sha256"] and git_blob == item["git_blob_sha"]
    print(f"{'PASS' if ok else 'FAIL'} {item['repository']}@{item['commit']}:{item['path']} sha256={sha256} git_blob={git_blob}")
    if not ok:
        failures.append(str(local_path))
if failures:
    raise SystemExit("Source identity mismatch: " + ", ".join(failures))
print(f"PASS: {len(manifest['sources'])} local immutable source identities verified (offline)")
