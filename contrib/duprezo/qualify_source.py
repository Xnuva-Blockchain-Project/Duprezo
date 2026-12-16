#!/usr/bin/env python3
"""DPZE-007 offline source/build qualification. No live node operations."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

BASE = "a055ca1d9d128aaa6809e470514a181354b6c848"
PROTECTED = [
    "src/kernel/chainparams.cpp", "src/chainparamsbase.cpp",
    "src/validation.cpp", "src/pow.cpp",
    "src/xnuva/randomx.h", "src/xnuva/randomx.cpp",
    "src/xnuva/randomx_context.h", "src/xnuva/randomx_context.cpp",
    "src/xnuva/randomx_seed_tracker.cpp", "src/xnuva/pow_validation.h",
    "src/xnuva/pow_validation.cpp", "src/primitives/block.cpp",
    "src/common/signmessage.cpp", "src/rpc/mining.cpp", "src/randomx",
    "src/bench/xnuva_randomx_startup.cpp", "src/bench/CMakeLists.txt",
    "src/qt/guiconstants.h"
]

# Compare relocated code with its exact historical blob, never a blanket exclusion.
RELOCATED = {
    "src/xnuva/randomx.h": "src/crypto/pow/randomx.h",
    "src/xnuva/randomx.cpp": "src/crypto/pow/randomx.cpp",
    "src/xnuva/randomx_context.h": "src/crypto/pow/randomx_context.h",
    "src/xnuva/randomx_context.cpp": "src/crypto/pow/randomx_context.cpp",
    "src/xnuva/randomx_seed_tracker.h": "src/consensus/pow/pow_seed_tracker.h",
    "src/xnuva/randomx_seed_tracker.cpp": "src/consensus/pow/pow_seed_tracker.cpp",
    "src/xnuva/pow_validation.h": "src/consensus/pow/pow_validation.h",
    "src/xnuva/pow_validation.cpp": "src/consensus/pow/pow_validation.cpp",
    "src/xnuva/shared_randomx_adapter.h": "src/crypto/pow/shared_randomx_adapter.h",
}
# Newer adapter files retain the reviewed pre-rebrand blob.
REBRANDING_BASE = "5c2e7cc3cb3c6b2ca85000c494b292000af0b0d9"
# R3B1: exact reviewed namespace/include/guard-only substitutions.
# Retain historical checks against the pre-relocation source, then check the
# canonical files against these exact reviewed blobs.
REVIEWED_POW_IDENTITIES = {
    "src/consensus/pow/pow_seed_tracker.cpp": "ab575f60b556a49bd8183d86f48917f67db4dba4",
    "src/consensus/pow/pow_seed_tracker.h": "0bcc35d144bd74a9965d48017863b4c45bcd3cfa",
    "src/consensus/pow/pow_validation.cpp": "66f151ad1042eb5a669af3367a58c44ed7b52414",
    "src/consensus/pow/pow_validation.h": "02f05abc72270a5355ad61b3d002c791f26f1084",
    "src/crypto/pow/randomx.cpp": "3d8d16e46ed24f5c78a31a56d27a37cbdb50d9e6",
    "src/crypto/pow/randomx.h": "ec985e14e85cccdd4ef70d24a9a140634954ba91",
    "src/crypto/pow/randomx_context.cpp": "8a679626ea4fb4b415d925aee31911015dcb0e30",
    "src/crypto/pow/randomx_context.h": "3b4b104865e7573369740d15937326fcaf164dd3",
    "src/crypto/pow/shared_randomx_adapter.h": "4d10abf296765c6ecdf3788e548390abc778316d",
}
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
    p.add_argument("--mining", required=True, type=Path)
    p.add_argument("--resilience", required=True, type=Path)
    p.add_argument("--localisation", required=True, type=Path)
    p.add_argument("--quantumshield", required=True, type=Path)
    p.add_argument("--amount", required=True, type=Path)
    p.add_argument("--fee-ratio", required=True, type=Path)
    p.add_argument("--tx-structure", required=True, type=Path)
    p.add_argument("--merkle", required=True, type=Path)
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
    native_modules = {
        "RANDOMX": shared, "ANCESTRY": ancestry, "TARGET_WORK": target_work,
        "MINING": a.mining.resolve(), "RESILIENCE": a.resilience.resolve(),
        "LOCALISATION": a.localisation.resolve(),
        "QUANTUMSHIELD_REFERENCE": a.quantumshield.resolve(),
        "AMOUNT": a.amount.resolve(), "FEE_RATIO": a.fee_ratio.resolve(),
        "TX_STRUCTURE": a.tx_structure.resolve(), "MERKLE": a.merkle.resolve(),
    }
    shared_pin = pins["RANDOMX"]
    vendor = json.loads((coin / "ProfundusModulePins.json").read_text())["vendor"]
    repos = [coin, shared, a.xnuva_reference.resolve(), a.randomx_reference.resolve(), ancestry, target_work,
             *native_modules.values()]
    if os.geteuid() == 0:
        p.error("Run qualification as an unprivileged user")
    if len({coin, *native_modules.values(), repos[2], repos[3]}) != 14:
        p.error("Distinct source checkouts required")
    if any(out == repo or out.is_relative_to(repo) for repo in repos):
        p.error("Evidence and builds must be outside source repositories")
    expected_repos = [(coin, a.candidate), (repos[2], vendor["xnuva_revision"]),
                      (repos[3], vendor["upstream_revision"])]
    expected_repos += [(repo, pins[key]) for key, repo in native_modules.items()]
    for repo, expected in expected_repos:
        if git(repo, "rev-parse", "HEAD") != expected:
            p.error("Exact commit required: " + expected)
        if git(repo, "status", "--porcelain", "--untracked-files=all"):
            p.error("Clean source checkout required: " + str(repo))
    os.umask(0o077)
    out.mkdir(parents=True, exist_ok=False)
    isolated = {key: out / folder for key, folder in {
        "HOME": "home", "TMPDIR": "tmp", "XDG_CONFIG_HOME": "config",
        "XDG_CACHE_HOME": "cache", "XDG_DATA_HOME": "data"}.items()}
    for folder in isolated.values():
        folder.mkdir()
    env = os.environ.copy()
    for key in ("BITCOIND", "BITCOINCLI", "BITCOINQT", "BITCOINWALLET", "BITCOINUTIL", "BITCOINTX"):
        env.pop(key, None)
    env.update({k: str(v) for k, v in isolated.items()})
    env.update(PYTHONDONTWRITEBYTECODE="1", QT_QPA_PLATFORM="offscreen")
    report = {"candidate": a.candidate, "baseline": BASE, "shared": shared_pin,
              "module_pins": {key: pins[key] for key in native_modules},
              "steps": {}, "protected": {}, "binaries": {},
              "scope": "offline source/build checks only; runtime release gates remain open"}
    def step(name, cmd):
        with (out / (name + ".log")).open("w") as log:
            rc = subprocess.run([str(x) for x in cmd], cwd=coin,
                                env=env, stdout=log, stderr=subprocess.STDOUT).returncode
        report["steps"][name] = rc
        return rc == 0
    try:
        # Allow only the explicitly reviewed P08 implementation substitutions.
        reviewed = {
            # Exact reviewed corrective validation blob (genesis + fixture integration).
            "src/validation.cpp": "486ce6ccac1b04c43a78382d943828f8dac6afd2",
            "src/rpc/mining.cpp": "b57944b7f7714a140cc021297c2212f78200366f",
            "src/bench/xnuva_randomx_startup.cpp": "aa4fd9e7b03f269e95cc8fe27141ac78a8872eef",
            "src/kernel/chainparams.cpp": "0aa76bffac1936ac8f80006bbafe4b63e9ee9449",
            "src/consensus/params.h": "f3cd9bc97e0f7e1e7c16ff4c5720ec8af3a5d4f8",
            "src/consensus/tx_check.cpp": "5cacc81e9f52dbef8eac2e27b0eb481ae6617a73",
            "src/consensus/merkle.cpp": "4b65b6c1ebcc80081563e3db4f663a36e1e972c2",
            "src/util/feefrac.h": "28973dcc1a9b35e99927cc4f66912a4f4d386",
        }
        # R3B2B: retain exact pre-cleanup identities as well as canonical replacements.
        for path, expected in {
            "src/validation.cpp": "ff5b14a3f37b600965f897d3e38e6f1537672db2",
            "src/rpc/mining.cpp": "3b6ddfaca2f6dd73f877711b53273e387e324ec7",
            "src/bench/xnuva_randomx_startup.cpp": "28c9897188de548250392fae1e612b045c7367a5"
        }.items():
            actual = git(coin, "rev-parse", "607c844bf8f611c28497349959b97472e8f2f0a7:" + path)
            report["protected"]["pre_r3b2b:" + path] = {"reviewed": expected, "candidate": actual, "match": actual == expected}
        for path in ("src/rpc/mining.cpp", "src/bench/xnuva_randomx_startup.cpp"):
            historical = git(coin, "rev-parse", BASE + ":" + path)
            prior = git(coin, "rev-parse", "607c844bf8f611c28497349959b97472e8f2f0a7:" + path)
            report["protected"]["historical:" + path] = {"baseline": historical, "candidate": prior, "match": historical == prior}
        for path, expected in reviewed.items():
            actual = git(coin, "rev-parse", a.candidate + ":" + path)
            report["protected"][path] = {"reviewed": expected, "candidate": actual, "match": actual == expected}
        others = git(coin, "diff", "--name-only", BASE, a.candidate, "--", "src/consensus",
                     ":(exclude)src/consensus/tx_check.cpp", ":(exclude)src/consensus/merkle.cpp", ":(exclude)src/consensus/params.h",
                     *[":(exclude)"+path for path in RELOCATED.values() if path.startswith("src/consensus/")])
        report["protected"]["remaining_consensus"] = {"match": not bool(others), "changed": others.splitlines()}
        for path in PROTECTED:
            if path in reviewed:
                continue  # Exact content already checked above, not an unrestricted exception.
            old = git(coin, "rev-parse", BASE + ":" + path)
            new = git(coin, "rev-parse", (REBRANDING_BASE if path in RELOCATED else a.candidate) + ":" + path)
            report["protected"][path] = {"baseline": old, "candidate": new, "match": old == new}
        for old_path, new_path in RELOCATED.items():
            old = git(coin, "rev-parse", REBRANDING_BASE + ":" + old_path)
            new = git(coin, "rev-parse", a.candidate + ":" + new_path)
            expected = REVIEWED_POW_IDENTITIES[new_path]
            report["protected"][new_path] = {"pre_rebranding": old, "reviewed_rebranding": expected, "candidate": new, "match": expected == new}
        if not all(x["match"] for x in report["protected"].values()):
            return 1
        if not step("pow_consumer_audit", [sys.executable, "-B", coin / "contrib/duprezo/audit_pow_consumers.py"]):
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
        if not step("configure", ["cmake", "-G", "Ninja", "-S", coin, "-B", build, "-DCMAKE_BUILD_TYPE=Release",
                    "-DBUILD_GUI=ON", "-DBUILD_GUI_TESTS=ON", "-DBUILD_TESTS=ON",
                    "-DENABLE_WALLET=ON", "-DENABLE_IPC=OFF", "-DWITH_USDT=OFF",
                    "-DWITH_QRENCODE=OFF", "-DINSTALL_MAN=OFF",
                    "-DDUPREZO_EXPERIMENTAL_BINARY_NAMES=ON",
                    "-DDUPREZO_TEST_SHARED_RANDOMX=ON",
                    "-DDUPREZO_NATIVE_CPU_MINING=ON", "-DDUPREZO_ENABLE_QUANTUMSHIELD=ON",
                    "-DXNUVA_SHARED_LOCALISATION=ON", "-DWITH_CCACHE=OFF",
                    "-DDUPREZO_SHARED_RANDOMX_SOURCE=" + str(shared),
                    *["-DFETCHCONTENT_SOURCE_DIR_DPZE_" + key + "=" + str(repo)
                      for key, repo in native_modules.items()],
                    "-DFETCHCONTENT_FULLY_DISCONNECTED=ON"]):
            return 1
        cache = {}
        for line in (build / "CMakeCache.txt").read_text().splitlines():
            if line.startswith(("//", "#")) or "=" not in line:
                continue
            key_type, value = line.split("=", 1)
            cache[key_type.split(":", 1)[0]] = value
        required_on = ["DUPREZO_TEST_SHARED_RANDOMX","DUPREZO_NATIVE_CPU_MINING","DUPREZO_ENABLE_QUANTUMSHIELD","BUILD_GUI","BUILD_GUI_TESTS","BUILD_TESTS","ENABLE_WALLET","XNUVA_SHARED_LOCALISATION","DUPREZO_EXPERIMENTAL_BINARY_NAMES"]
        bad = {key: cache.get(key) for key in required_on if cache.get(key) != "ON"}
        for key in ("ENABLE_IPC", "PROFUNDUS_TEST_QUEUED_IMPORT_FAULT"):
            if key in cache and cache[key] not in ("OFF", "FALSE", "0"):
                bad[key] = cache[key]
        report["configured_feature_preflight"] = {
            "required": {key: cache.get(key) for key in required_on},
            "unexpected": bad,
            "pass": not bool(bad),
        }
        if bad:
            raise RuntimeError("Production feature configuration mismatch: " + str(bad))
        if not step("compile", ["cmake", "--build", build, "--parallel", a.jobs]):
            return 1
        if not step("test_inventory", ["ctest", "--test-dir", build, "--show-only=json-v1"]):
            return 1
        inventory = json.loads((out / "test_inventory.log").read_text())
        names = {t["name"] for t in inventory["tests"]}
        report["registered_tests"] = sorted(names)
        required = {"xnuva_shared_randomx_tests", "native_cpu_mining_tests",
                    "native_mainnet_mining_gate_tests", "profundus_adapter_tests",
                    "profundus_wallet_recovery_tests", "profundus_native_wallet_tests", "test_bitcoin-qt",
                    "transaction_tests", "merkle_tests", "amount_tests", "feefrac_tests",
                    "shared_consensus_equivalence_tests"}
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
        report["native_module_clean_after"] = all(not git(repo, "status", "--porcelain", "--untracked-files=all") and git(repo, "rev-parse", "HEAD") == expected for repo, expected in expected_repos)
        (out / "qualification.json").write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")
        if not report["source_clean_after"] or not report["shared_clean_after"] or not report["native_module_clean_after"]:
            raise RuntimeError("Source checkout changed during qualification")

if __name__ == "__main__":
    sys.exit(main())
