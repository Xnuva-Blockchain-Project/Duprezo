# DPZE-PROFUNDUS-009 — T620 handover

## Candidate and boundary

The green P07 native shared RandomX integration is preserved. P08 shared consensus-equivalence qualification is pending (run 47120555215). Preparation may proceed while GitHub runs; review any failures before treating T620 results as release evidence. This development branch is not a released binary.

T620 host inventory previously showed Ubuntu 22.04, OpenSSL 3.0, GCC 11, CMake 3.22 and no Qt6. Do not upgrade host packages or modify existing services. Use the same isolation pattern as Aurzola: Debian trixie Docker, bounded CPU/RAM, unprivileged container process, isolated source and evidence. Do not run concurrently with Aurzola/Denzuve qualification unless capacity has been explicitly reviewed.

## 1. Acquire sources only

Set CANDIDATE to the reviewed full commit SHA. Select a new campaign directory on /mnt/data, owned by the normal user. Retain full source ancestry for original-baseline comparison.

```bash
set -euo pipefail
umask 077
ROOT="/mnt/data/duprezo-profundus-$(date +%Y%m%d-%H%M%S)"
mkdir "$ROOT"
git clone --no-checkout --single-branch --branch development/duprezo-profundus \
  https://github.com/Xnuva-Blockchain-Project/Duprezo.git "$ROOT/source"
git -C "$ROOT/source" checkout --detach "$CANDIDATE"
python3 -B "$ROOT/source/contrib/duprezo/prepare_t620.py" \
  --candidate "$CANDIDATE" --workspace "$ROOT/qualification" --jobs 8
printf '%s\n' "$ROOT" > "$HOME/duprezo-profundus-workspace"
```

This acquires eleven pinned module checkouts and two exact vendor references and writes prepared.json containing the full offline runner command. It starts no node, build, mining process or service. A failed acquisition is not a PASS. Use a fresh workspace after correcting the failure.

## 2. Toolchain preparation

Inspect the existing T620 container workload and capacity first: docker ps, free -h, nproc, df -h /mnt/data. Build the candidate-specific toolchain image from contrib/duprezo/Dockerfile.t620 only after confirming capacity. Record its exact image ID and package inventory. The image tag is a convenience, not an immutable evidence identifier.

```bash
ROOT="$(cat "$HOME/duprezo-profundus-workspace")"
docker build -t duprezo-profundus-t620:qualification \
  -f "$ROOT/source/contrib/duprezo/Dockerfile.t620" "$ROOT/source/contrib/duprezo"
docker image inspect --format '{{.Id}}' duprezo-profundus-t620:qualification \
  > "$ROOT/toolchain-image-id"
```

## 3. Execute only on approval and available capacity

Run the saved argv without shell interpolation. Preserve the same absolute mount path so that all manifest-pinned source paths resolve inside the container. Network disabled, no live data mounts, host UID/GID, 10 CPU limit and 64 GiB RAM ceiling (adjust downward if required by capacity). The qualification runner creates a fresh evidence directory, isolated HOME and Qt offscreen environment.

```bash
ROOT="$(cat "$HOME/duprezo-profundus-workspace")"
IMAGE="$(cat "$ROOT/toolchain-image-id")"
docker run --rm --network none --cpus 10 --memory 64g \
  --user "$(id -u):$(id -g)" --mount "type=bind,src=$ROOT,dst=$ROOT" \
  --workdir "$ROOT" "$IMAGE" python3 -B -c \
  'import json,subprocess,sys; p=json.load(open(sys.argv[1])); sys.exit(subprocess.call(p["qualification_argv"]))' \
  "$ROOT/qualification/prepared.json"
```

The source runner requires a fresh output directory and rejects missing, failed or skipped registered CTest suites. Review qualification.json, build and test logs, JUnit and binary hashes. A failed or interrupted campaign is not a release PASS. Do not delete evidence or weaken validation to obtain green results.

## 4. Remaining release gates

Approved artwork and GUI runtime, all-module integration build, functional testing, independent fixed-tip historical replay, wallet/treasury accounting, receiving-node acceptance, restart/recovery, and 24–48 hours sustained operation are required. See DPZE-007-RUNTIME-QUALIFICATION.md. Quantum Shield is currently isolated candidate code, not live enforcement. The original live network, wallets, configuration, monetary policy and existing services remain untouched. The Golden Standard and explicit production approval remain mandatory.
