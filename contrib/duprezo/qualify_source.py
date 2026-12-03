#!/usr/bin/env python3
"""DPZE-007 offline source/build qualification. No live node operations."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

BASE = "a055ca1d9d128aaa6809e470514a181354b6c848"
SHARED = "97fbbed78b24f089cafb20c89d5fd42579077b4b"
PROTECTED = [
    "src/kernel/chainparams.cpp", "src/chainparamsbase.cpp",
    "src/consensus", "src/validation.cpp", "src/pow.cpp",
    "src/xnuva/randomx.h", "src/xnuva/randomx.cpp",
    "src/xnuva/randomx_context.h", "src/xnuva/randomx_context.cpp",
    "src/xnuva/randomx_seed_tracker.cpp", "src/xnuva/pow_validation.h",
    "src/xnuva/pow_validation.cpp", "src/primitives/block.cpp",
    "src/common/signmessage.cpp", "src/rpc/mining.cpp", "src/randomx",
    "src/bench/xnuva_randomx_startup.cpp", "src/bench/CMakeLists.txt",
    "src/qt/guiconstants.h"
]

def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--candidate", required=True, help="Exact approved candidate commit")
    p.add_argument("--shared", required=True, type=Path)
    p.add_argument("--xnuva-reference", required=True, type=Path)
    p.add_argument("--randomx-reference", required=True, type=Path)
    p.add_argument("--ancestry", required=True, type=Path, help="Clean pinned shared ancestry checkout")
    p.add_argument("--target-work", required=True, type=Path, help="Clean pinned shared target-work checkout")
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--jobs", type=int, default=2)
    a = p.parse_args()
    if a.jobs < 1:
        p.error("Positive jobs required")
    coin = Path(__file__).resolve().parents[2]
    shared = a.shared.resolve()
    out = a.output.resolve()
    ancestry = a.ancestry.resolve()
    target_work = a.target_work.resolve()
    pins = {m["id"]: m["revision"] for m in json.loads((coin / "ProfundusModulePins.json").read_text())["modules"]}
    repos = [coin, shared, a.xnuva_reference.resolve(), a.randomx_reference.resolve(), ancestry, target_work]
    if any(out == repo or out.is_relative_to(repo) for repo in repos):
        p.error("Evidence and builds must be outside source repositories")
    for repo, expected in [(coin, a.candidate), (shared, SHARED), (ancestry, pins["ANCESTRY"]), (target_work, pins["TARGET_WORK"])]:
        if git(repo, "rev-parse", "HEAD") != expected:
            p.error("Exact commit required: " + expected)
        if git(repo, "status", "--porcelain", "--untracked-files=all"):
            p.error("Clean source checkout required: " + str(repo))
    out.mkdir(parents=True, exist_ok=False)
    report = {"candidate": a.candidate, "baseline": BASE, "shared": SHARED,
              "steps": {}, "protected": {}, "binaries": {},
              "scope": "offline source/build checks only; runtime release gates remain open"}
    def step(name, cmd):
        with (out / (name + ".log")).open("w") as log:
            rc = subprocess.run([str(x) for x in cmd], cwd=coin,
                                stdout=log, stderr=subprocess.STDOUT).returncode
        report["steps"][name] = rc
        return rc == 0
    try:
        for path in PROTECTED:
            old = git(coin, "rev-parse", BASE + ":" + path)
            new = git(coin, "rev-parse", a.candidate + ":" + path)
            report["protected"][path] = {"baseline": old, "candidate": new, "match": old == new}
        if not all(x["match"] for x in report["protected"].values()):
            return 1
        if not step("evidence_tests", [sys.executable, "-B", "-m", "unittest", "discover",
                    "-s", coin / "contrib/duprezo", "-p", "test_qualification_evidence.py"]):
            return 1
        if not step("vendor", [sys.executable, "-B", coin / "contrib/duprezo/verify_randomx_vendor.py",
                               coin, repos[2], repos[3]]):
            return 1
        if not step("miner_syntax", ["bash", "-n", coin / "miner.sh"]):
            return 1
        build = out / "build"
        if not step("configure", ["cmake", "-S", coin, "-B", build,
                    "-DBUILD_GUI=ON", "-DBUILD_GUI_TESTS=ON", "-DBUILD_TESTS=ON",
                    "-DENABLE_WALLET=ON", "-DENABLE_IPC=OFF", "-DWITH_USDT=OFF",
                    "-DWITH_QRENCODE=OFF", "-DINSTALL_MAN=OFF",
                    "-DDUPREZO_EXPERIMENTAL_BINARY_NAMES=ON",
                    "-DDUPREZO_TEST_SHARED_RANDOMX=ON",
                    "-DDUPREZO_SHARED_RANDOMX_SOURCE=" + str(shared),
                    "-DFETCHCONTENT_SOURCE_DIR_DPZE_ANCESTRY=" + str(ancestry),
                    "-DFETCHCONTENT_SOURCE_DIR_DPZE_TARGET_WORK=" + str(target_work),
                    "-DFETCHCONTENT_FULLY_DISCONNECTED=ON"]):
            return 1
        if not step("compile", ["cmake", "--build", build, "--parallel", a.jobs]):
            return 1
        if not step("test_inventory", ["ctest", "--test-dir", build, "--show-only=json-v1"]):
            return 1
        inventory = json.loads((out / "test_inventory.log").read_text())
        names = {t["name"] for t in inventory["tests"]}
        report["registered_tests"] = sorted(names)
        required = {"xnuva_shared_randomx_tests", "test_bitcoin-qt"}
        if not required <= names:
            report["missing_tests"] = sorted(required - names)
            return 1
        for name in ["duprezo", "duprezod", "duprezo-cli", "duprezo-qt",
                     "duprezo-wallet", "duprezo-tx", "duprezo-util"]:
            path = build / "bin" / name
            if not path.is_file():
                report["missing_binary"] = name
                return 1
            with path.open("rb") as handle:
                report["binaries"][name] = hashlib.file_digest(handle, "sha256").hexdigest()
        ok = step("regression", ["ctest", "--test-dir", build, "--output-on-failure",
                   "--no-tests=error", "--parallel", "1", "--output-junit", out / "ctest.xml"])
        junit = out / "ctest.xml"
        if not junit.is_file():
            report["regression_status"] = "BLOCKED: missing JUnit evidence"
            return 1
        cases = ET.parse(junit).getroot().findall(".//testcase")
        executed = {case.get("name") for case in cases}
        skipped = [case.get("name") for case in cases if case.find("skipped") is not None or case.get("status") in ("notrun", "disabled")]
        failed = [case.get("name") for case in cases if case.find("failure") is not None or case.find("error") is not None]
        report["regression_evidence"] = {"missing": sorted(names - executed), "skipped": skipped, "failed": failed}
        return int(not ok or bool(names - executed) or bool(skipped) or bool(failed))
    finally:
        report["source_clean_after"] = not bool(git(coin, "status", "--porcelain", "--untracked-files=all"))
        report["shared_clean_after"] = not bool(git(shared, "status", "--porcelain", "--untracked-files=all"))
        report["native_module_clean_after"] = all(not git(repo, "status", "--porcelain", "--untracked-files=all") and git(repo, "rev-parse", "HEAD") == pins[key] for repo, key in [(ancestry, "ANCESTRY"), (target_work, "TARGET_WORK")])
        (out / "qualification.json").write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")
        if not report["source_clean_after"] or not report["shared_clean_after"] or not report["native_module_clean_after"]:
            raise RuntimeError("Source checkout changed during qualification")

if __name__ == "__main__":
    sys.exit(main())
