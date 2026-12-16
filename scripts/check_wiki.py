#!/usr/bin/env python3
"""Read-only SHA-256 check for Markdown sources listed in wiki/sources.json."""
import hashlib
import json
from pathlib import Path
import re
import sys

MAX_BYTES = 2 * 1024 * 1024
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\.md")
DIGEST = re.compile(r"[0-9a-f]{64}")


def safe_read(root, path):
    relative = path.relative_to(root)
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError("symbolic links are not allowed")
    if not path.is_file():
        raise ValueError("file missing or not a regular file")
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("file exceeds the size limit")
    return data


def fingerprint(data):
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate manifest entry")
        result[key] = value
    return result


def check(root):
    root = root.resolve()
    try:
        manifest = json.loads(
            safe_read(root, root / "wiki" / "sources.json").decode("utf-8"),
            object_pairs_hook=unique_keys,
        )
        if not isinstance(manifest, dict) or not manifest:
            raise ValueError("manifest must be a nonempty object")
    except (OSError, ValueError):
        return 2, ["ERROR: cannot read a valid wiki/sources.json."]

    changed = []
    errors = []
    for name, expected in sorted(manifest.items()):
        if not NAME.fullmatch(name) or not isinstance(expected, str) or not DIGEST.fullmatch(expected):
            errors.append("ERROR: each entry needs a flat Markdown filename and SHA-256 digest.")
            continue
        try:
            actual = fingerprint(safe_read(root, root / "raw" / name))
        except (OSError, ValueError):
            errors.append(f"ERROR: raw/{name} is missing or unsafe to read.")
            continue
        if actual != expected:
            changed.append(f"STALE: raw/{name} changed; review the linked wiki page before updating its digest.")
    if errors:
        return 2, errors + changed
    if changed:
        return 1, changed
    return 0, [f"OK: {len(manifest)} sources match the recorded fingerprints."]


if __name__ == "__main__":
    status, lines = check(Path(__file__).resolve().parent.parent)
    print("\n".join(lines))
    sys.exit(status)
