#!/usr/bin/env python3
"""Fail when plugin files changed but the version did not: installed copies only update on a new version."""
import json
import subprocess
import sys

MANIFESTS = sys.argv[1].split(",")  # the first one is the source of the version
CONTENT = sys.argv[2:]


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.strip()


def versions(path):
    data = json.load(open(path, encoding="utf-8"))
    return [data["version"]] if "version" in data else [p["version"] for p in data["plugins"]]


found = {path: versions(path) for path in MANIFESTS}
if len({v for vs in found.values() for v in vs}) != 1:
    sys.exit(f"versions differ: {found}")
bumped = git("log", "-1", "--format=%H", "-G", '"version"', "--", MANIFESTS[0])
changed = git("diff", "--name-only", bumped, "HEAD", "--", *CONTENT)
if changed:
    sys.exit(f"changed since version {found[MANIFESTS[0]][0]}, bump it:\n{changed}")
print(f"ok: {found[MANIFESTS[0]][0]}")
