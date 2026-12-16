#!/usr/bin/env python3
"""Acquire exact dependency checkouts and prepare, but do not execute, offline qualification."""
import argparse
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys

BASE = "a055ca1d9d128aaa6809e470514a181354b6c848"
MODULES = {
    "RANDOMX": ("Xnuva-RandomX-Engine", "--shared"),
    "ANCESTRY": ("Xnuva-Blockchain-Ancestry", "--ancestry"),
    "TARGET_WORK": ("Xnuva-PoW-Target-Chainwork", "--target-work"),
    "MINING": ("Xnuva-Mining-Module", "--mining"),
    "RESILIENCE": ("Xnuva-Difficulty-Resilience", "--resilience"),
    "LOCALISATION": ("Localisation", "--localisation"),
    "QUANTUMSHIELD_REFERENCE": ("Aurzola", "--quantumshield"),
    "AMOUNT": ("Xnuva-Atomic-Amount-Arithmetic", "--amount"),
    "FEE_RATIO": ("Xnuva-Fee-Ratio-Arithmetic", "--fee-ratio"),
    "TX_STRUCTURE": ("Xnuva-Transaction-Structure", "--tx-structure"),
    "MERKLE": ("Xnuva-Merkle-Commitment", "--merkle"),
}

def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()

def verify(repo, revision):
    if git(repo, "rev-parse", "HEAD") != revision:
        raise ValueError("Unexpected revision: " + str(repo))
    if git(repo, "status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Dirty checkout: " + str(repo))

def immutable_revision(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("Full immutable Git SHA required")
    return value

def fetch_exact(destination, repository, revision):
    immutable_revision(revision)
    destination.mkdir()
    git(destination, "init", "-q")
    git(destination, "remote", "add", "origin", "https://github.com/" + repository + ".git")
    git(destination, "fetch", "--no-tags", "--depth=1", "origin", revision)
    git(destination, "checkout", "--detach", "FETCH_HEAD")
    verify(destination, revision)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", required=True, type=immutable_revision)
    parser.add_argument("--workspace", required=True, type=Path)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    if os.geteuid() == 0 or args.jobs < 1:
        parser.error("Unprivileged user and positive job count required")
    source = Path(__file__).resolve().parents[2]
    workspace = args.workspace.resolve()
    if workspace == source or workspace.is_relative_to(source) or source.is_relative_to(workspace):
        parser.error("Use a new workspace separate from the source checkout")
    verify(source, args.candidate)
    subprocess.run(["git", "-C", str(source), "merge-base", "--is-ancestor", BASE, args.candidate], check=True)
    data = json.loads((source / "ProfundusModulePins.json").read_text())
    pins = {item["id"]: item for item in data["modules"]}
    if data["schema"] != 1 or len(pins) != len(data["modules"]) or not MODULES.keys() <= pins.keys():
        raise ValueError("Invalid module manifest")
    for key, (name, _) in MODULES.items():
        if pins[key]["repository"] != "Xnuva-Blockchain-Project/" + name:
            raise ValueError("Unexpected repository: " + key)
        immutable_revision(pins[key]["revision"])
    vendor = data["vendor"]
    for key in ("xnuva_revision", "upstream_revision"):
        immutable_revision(vendor[key])
    os.umask(0o077)
    workspace.mkdir(parents=True, exist_ok=False)
    dependencies = workspace / "dependencies"
    dependencies.mkdir()
    argv = [sys.executable, "-B", str(source / "contrib/duprezo/qualify_source.py"),
            "--candidate", args.candidate, "--output", str(workspace / "evidence"),
            "--jobs", str(args.jobs)]
    inventory = {}
    for key, (name, flag) in MODULES.items():
        destination = dependencies / key.lower()
        repository = pins[key]["repository"]
        revision = pins[key]["revision"]
        fetch_exact(destination, repository, revision)
        inventory[key] = {"repository": repository, "revision": revision, "path": str(destination)}
        argv += [flag, str(destination)]
    for key, repository, revision, flag in (
        ("vendor-xnuva", "Xnuva-Blockchain-Project/Xnuva", vendor["xnuva_revision"], "--xnuva-reference"),
        ("vendor-upstream", "tevador/RandomX", vendor["upstream_revision"], "--randomx-reference"),
    ):
        destination = dependencies / key
        fetch_exact(destination, repository, revision)
        inventory[key] = {"repository": repository, "revision": revision, "path": str(destination)}
        argv += [flag, str(destination)]
    verify(source, args.candidate)
    record = {"candidate": args.candidate, "source": str(source),
              "dependencies": inventory, "qualification_argv": argv,
              "scope": "acquisition only; no build, live node access or qualification PASS"}
    (workspace / "prepared.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    print("Prepared immutable sources:", workspace)
    print("Run only after approval of the exact candidate and available T620 capacity:")
    print(shlex.join(argv))
    return 0

if __name__ == "__main__":
    sys.exit(main())
