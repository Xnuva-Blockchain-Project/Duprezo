#!/usr/bin/env python3
"""Offline Git-object comparison for DPZE-004; no build or node access.

Usage: python3 contrib/duprezo/verify_randomx_vendor.py DUPREZO_REPO XNUVA_REPO RANDOMX_REPO
Repositories must already contain the pinned commits. No fetch is performed.
"""
import argparse
import subprocess
import sys

BASE = "a055ca1d9d128aaa6809e470514a181354b6c848"
PIN = "853a3171ece198f60b5125a16dca83d68a8f53c3"
UPSTREAM = "aaafe71322df6602c21a5c72937ac284724ae561"


def inventory(repo, commit, prefix=""):
    tree = commit + (":" + prefix if prefix else "")
    raw = subprocess.check_output(
        ["git", "-C", repo, "ls-tree", "-r", "-z", tree]
    )
    result = {}
    for record in raw.split(b"\0"):
        if not record:
            continue
        metadata, path = record.split(b"\t", 1)
        mode, kind, oid = metadata.split()
        result[path] = (mode, kind, oid)
    if not result:
        raise ValueError("Empty tree: " + tree)
    return result


def compare(label, left, right):
    differences = sorted(
        path for path in left.keys() | right.keys()
        if left.get(path) != right.get(path)
    )
    print(f"{label}: {len(left)} vs {len(right)} entries; "
          f"{len(differences)} differences")
    for path in differences:
        print(repr(path), left.get(path), right.get(path))
    return not differences


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("duprezo")
    parser.add_argument("xnuva")
    parser.add_argument("randomx")
    args = parser.parse_args()
    try:
        duprezo = inventory(args.duprezo, BASE, "src/randomx")
        xnuva = inventory(args.xnuva, PIN, "src/randomx")
        upstream = inventory(args.randomx, UPSTREAM)
        results = [
            compare("Duprezo / shared vendor pin", duprezo, xnuva),
            compare("Duprezo / upstream", duprezo, upstream),
            compare("Shared vendor pin / upstream", xnuva, upstream),
        ]
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 2
    if not all(results):
        print("REVIEW REQUIRED: differences must be classified; no equivalence claim")
        return 1
    print("PASS: exact recursive Git entry equality only; not runtime qualification")
    return 0


if __name__ == "__main__":
    sys.exit(main())
