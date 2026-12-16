#!/usr/bin/env python3
"""Restore the standalone site's original downloads after the shared build."""
import argparse
from hashlib import sha1
import json
from pathlib import Path
import re
import shutil
import subprocess

from check_site import Links
from publish_assets import ROOT, contained


def blob_id(data):
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def originals(root, revision, files):
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("Expected a full Git commit ID")
    tree = subprocess.check_output(["git", "ls-tree", "-rz", revision], cwd=root)
    blobs = {}
    for item in tree.split(b"\0"):
        if item:
            header, name = item.decode().split("\t", 1)
            mode, kind, oid = header.split()
            if mode in {"100644", "100755"} and kind == "blob":
                blobs[name] = oid
    for path, expected in files.items():
        if not expected or blobs.get(path) != expected:
            raise ValueError(f"Original file does not match the pinned tree: {path}")


def restore(site, root=ROOT):
    index = json.loads((root / "docs/standalone-files.json").read_text())
    mapping = json.loads((root / "docs/file-map.json").read_text())
    files = index["files"]
    originals(root, index["revision"], files)
    aliases = set(mapping["published_files"])
    if not aliases.issubset(files) or set(mapping["files"].values()).intersection(files):
        raise ValueError("Original and current download paths must be distinct")
    for name, expected in files.items():
        target = contained(site, name)
        if target.is_file():
            current = target.read_bytes()
            if blob_id(current) == expected:
                continue
            # The shared build initially copies the current PDF to each alias.
            if name not in aliases or current != contained(root, mapping["files"][name]).read_bytes():
                raise ValueError(f"Refusing to replace unrelated content: {name}")
        data = subprocess.check_output(["git", "cat-file", "blob", expected], cwd=root)
        if blob_id(data) != expected:
            raise ValueError(f"Incorrect Git blob: {name}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        if blob_id(target.read_bytes()) != expected:
            raise ValueError(f"Incorrect published bytes: {name}")

    archive = root / "docs/original-index.html"
    parsed = Links()
    parsed.feed(archive.read_text(encoding="utf-8"))
    for href in parsed.links:
        if href.startswith("https://") or href in {"./", "./#archive"}:
            continue
        if href not in files or not contained(site, href).is_file():
            raise ValueError(f"Missing original index target: {href}")
    shutil.copyfile(archive, contained(site, "original.html"))
    print(f"Verified the original index and {len(files)} original downloads")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    args = parser.parse_args()
    restore(args.site)
