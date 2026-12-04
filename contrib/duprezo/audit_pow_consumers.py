#!/usr/bin/env python3
"""Fail closed on legacy PoW consumers before production compilation."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEGACY = re.compile(
    r"xnuva/(?:randomx(?:_context|_seed_tracker)?|pow_validation|shared_randomx_adapter)\.(?:h|cpp)\b"
    r"|\bxnuva\s*::\s*(?:RandomX(?:Seed|SeedHeight|HashV2|HeaderHashV2|ResourceError|MiningHasher|LightCache|LightContextCache|SequentialSeedTracker)|ResolveRandomXSeed|RANDOMX_SEED_EPOCH_(?:BLOCKS|LAG)|PoWValidationResult|Validate(?:RandomX)?ProofOfWork|shared_adapter)\b"
)
# Broad imports can hide unqualified uses of the old namespace aliases.
BROAD = re.compile(r"\busing\s+namespace\s+(?:::)?xnuva\s*;")
# These paths contain the intentional transitional compatibility declarations.
# Never exempt any consumer files from the legacy-reference scan.
CANONICAL = {
    "src/crypto/pow/randomx.h", "src/crypto/pow/randomx_context.h",
    "src/crypto/pow/shared_randomx_adapter.h",
    "src/consensus/pow/pow_seed_tracker.h", "src/consensus/pow/pow_validation.h",
}
SUFFIXES = {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx", ".ipp",
            ".inl", ".inc", ".cmake", ".in", ".py", ".sh", ".am", ".ac", ".mk",
            ".mm", ".m", ".pro", ".pri"}


def audit(root):
    tracked = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"])
    hits = []
    scanned = 0
    for name in tracked.decode("utf-8", "surrogateescape").split("\0"):
        if not name:
            continue
        path = root / name
        # All tracked native/build sources, including test and benchmark files.
        # Historical documentation and evidence scripts are not C++ consumers.
        if not (name.startswith(("src/", "cmake/")) or "/" not in name):
            continue
        if path.suffix not in SUFFIXES and path.name not in {"CMakeLists.txt", "Makefile"}:
            continue
        if not path.is_file():
            raise RuntimeError("Missing tracked source: " + name)
        scanned += 1
        for line_no, line in enumerate(path.read_text(encoding="utf-8", errors="surrogateescape").splitlines(), 1):
            if LEGACY.search(line) or BROAD.search(line):
                hits.append(f"{name}:{line_no}: {line.strip()}")
    if scanned == 0:
        raise RuntimeError("No tracked native/build files scanned")
    print(f"Scanned {scanned} tracked native/build files")
    for hit in hits:
        print(hit)
    print("FAIL: legacy consumers remain" if hits else "PASS: no explicit legacy consumers or broad xnuva imports")
    print("Transitional aliases are not removed by this audit; compilation remains mandatory.")
    return int(bool(hits))


if __name__ == "__main__":
    sys.exit(audit(ROOT))
