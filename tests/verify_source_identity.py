#!/usr/bin/env python3
"""Verify immutable cross-repository source identities recorded by the proposal."""
import hashlib
import json
import sys
import urllib.request

manifest_path = sys.argv[1]
manifest = json.load(open(manifest_path, encoding="utf-8"))
failures = []
for item in manifest["sources"]:
    url = f"https://raw.githubusercontent.com/{item['repository']}/{item['commit']}/{item['path']}"
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read()
    sha256 = hashlib.sha256(data).hexdigest()
    git_blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\\0" + data).hexdigest()
    ok = sha256 == item["sha256"] and git_blob == item["git_blob_sha"]
    print(f"{'PASS' if ok else 'FAIL'} {item['repository']}@{item['commit']}:{item['path']} sha256={sha256} git_blob={git_blob}")
    if not ok:
        failures.append(item["repository"] + ":" + item["path"])
if failures:
    raise SystemExit("Source identity mismatch: " + ", ".join(failures))
print(f"PASS: {len(manifest['sources'])} immutable source identities verified")
