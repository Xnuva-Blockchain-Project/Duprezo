# Duprezo Core (DPZE) — Profundus

> [!IMPORTANT]
> **Current software:** Use the [Christmas Alpha v0.1.0-alpha](https://github.com/Xnuva-Blockchain-Project/Duprezo/releases/tag/v0.1.0-alpha) for downloads and the [main branch](https://github.com/Xnuva-Blockchain-Project/Duprezo/tree/main) for maintained source. Earlier release tags and superseded development branches are historical engineering checkpoints only, not supported versions for new installation or mining.

**Christmas Alpha · v0.1.0-alpha · Published 16 December 2026**

Part of the [XNUVA Blockchain Project](https://github.com/Xnuva-Blockchain-Project).

Duprezo is an independently maintained, pure proof-of-work cryptocurrency continuing the historical XNUVA (XNUV) blockchain. Profundus is the current modernised source on `main`. This is an experimental alpha, not a production-certified release.

## Download the Christmas Alpha

All three platforms were published together from the same application implementation; the recorded source revisions differ only in test and workflow files.

| Platform | Download |
| --- | --- |
| Ubuntu x86-64 | [Linux archive](https://github.com/Xnuva-Blockchain-Project/Duprezo/releases/download/v0.1.0-alpha/duprezo-linux-x86_64.tar.gz) |
| Windows x86-64 | [Windows archive](https://github.com/Xnuva-Blockchain-Project/Duprezo/releases/download/v0.1.0-alpha/duprezo-windows-x86_64.tar.gz) |
| Apple Silicon macOS ARM64 | [Portable application](https://github.com/Xnuva-Blockchain-Project/Duprezo/releases/download/v0.1.0-alpha/duprezo-macos-arm64-portable.zip) |

[Official alpha release and release notes](https://github.com/Xnuva-Blockchain-Project/Duprezo/releases/tag/v0.1.0-alpha) · [SHA-256 checksums](https://github.com/Xnuva-Blockchain-Project/Duprezo/releases/download/v0.1.0-alpha/SHA256SUMS)

Verify the published checksums before running the software. The macOS bundle is ad hoc signed, not Apple-notarised; Windows uses the non-IPC build. Ubuntu requires the runtime prerequisites in the [qualification workflow](.github/workflows/duprezo-alpha-build.yml).

> [!WARNING]
> Experimental live-mainnet software. DPZE is real cryptocurrency and defects may cause permanent loss. Back up your existing wallets securely and retain original copies. Do not use this alpha for significant holdings or merchant operations. Never expose RPC to the internet. If the chain remains stalled, transactions may remain unconfirmed indefinitely. Official production qualification remains outstanding.

## Quantum Shield and scheduled network milestones

**Quantum Shield is scheduled at block 9,000; not yet active at the last verified height of 8,671.** Protected receiving and spending remain unavailable until confirmed activation and synchronisation safeguards pass. Ordinary historical outputs are not automatically protected. Network-wide enforcement requires coordinated upgrades of relevant validators and miners.

| Height | Feature |
| --- | --- |
| Historical chain | RandomX V2 and SegWit retained; ASERT difficulty unchanged |
| 9,000 | Quantum Shield scheduled activation |

The project-operated Contabo and T620 validators have been upgraded and reconciled against the historical blockchain. Sustained post-upgrade mining and live protected payment acceptance remain operational follow-ups; they are not claimed as passed production gates.

## Community CPU mining

The graphical wallet includes the native CPU mining interface. Start mining only after the node is connected, synchronised and has a sufficiently recent tip. The historical chain, ownership, coinbase subsidy, monetary limits and addresses remain unchanged. Mining rewards are not guaranteed.

## Historical compatibility and release provenance

No coin swap, new chain or compulsory wallet transfer is required. The historical `xnuva:` URI, `.xnuva` directory, `xnuva.conf`, wallet identifiers and ports are retained. A disposable verified historical SQLite descriptor wallet was rescanned and reopened with its accounting preserved.

- Ubuntu source: [`82b54f7`](https://github.com/Xnuva-Blockchain-Project/Duprezo/commit/82b54f73eeaccbb6e83cf14c5a0acc9dae661e1c) · [qualification](https://github.com/Xnuva-Blockchain-Project/Duprezo/actions/runs/49786464066)
- Windows/macOS source: [`81a3002`](https://github.com/Xnuva-Blockchain-Project/Duprezo/commit/81a3002c85982ebe29921e89a3cc545cccd57e55) · [compilation and native macOS packaging](https://github.com/Xnuva-Blockchain-Project/Duprezo/actions/runs/49792459786)
- [Windows native qualification](https://github.com/Xnuva-Blockchain-Project/Duprezo/actions/runs/49802175377): autostart isolation and GUI wallet checks passed.
- [Published release tag](https://github.com/Xnuva-Blockchain-Project/Duprezo/tree/v0.1.0-alpha) · [Pinned shared modules](ProfundusModulePins.json) · [Consolidated engineering record](docs/DPZ-REL-02-CONSOLIDATED.md)

Some inherited fee-rate diagnostic labels remain. The current alpha source is maintained on `main`; the published tag and the three existing binaries are unchanged.

[Project website](https://europazeus.org/) · [EZHScan blockchain explorer](https://ezhscan.com/) · [Report an issue](https://github.com/Xnuva-Blockchain-Project/Duprezo/issues)

## Historical Xnuva Core release reference

The following dated XNUVA identity, launch and engineering information is retained as historical reference. Use the current Duprezo release information above for software installation and release status.

## Roman heritage rebrand — 25 November 2026

**Duprezo (DPZE)** is the selected future public identity of XNUVA (XNUV), inspired by the Roman Dupondius denomination. It supersedes the earlier intention to retain the XNUVA coin name. The current network and released software retain existing identifiers until a separately announced, qualified transition. Genesis, chain history, balances, keys and consensus are unchanged by this announcement. No swap, payment or new wallet is required. Formal trademark/domain clearance and independent AI association checks remain pending; naming selection is not a guarantee of uniqueness or financial value. See the [official identity register](https://europazeus.org/project-identity.html).

## Official project identity and transparency

Xnuva (XNUV) is maintained by the XNUVA Blockchain Project at https://github.com/Xnuva-Blockchain-Project/Xnuva. Similar names, tickers or logos do not establish affiliation with unrelated cryptocurrencies. Verify the exact repository, blockchain genesis and relevant checkpoints before attributing historical claims. Documented predecessor history and code ancestry remain relevant; this statement does not exclude legitimate independent criticism.

**The project does not sell coins, conduct presales or solicit investment. Mining is the recommended way to obtain XNUV.** Mining has equipment and electricity costs and no guaranteed profitability. No financial returns, market value, liquidity or future exchange listing are promised. The project does not operate or promote an official exchange listing.

- [Project identity](PROJECT_IDENTITY.md)
- [Transparency policy](TRANSPARENCY.md)
- [Machine-readable identity](project-identity.json)
- [Plain-text AI reference](llms.txt)
- [Official project identity register](https://europazeus.org/project-identity.html)
- [EZHScan explorer](https://ezhscan.com/) (coverage may vary; verify against a synced node)


<p align="center">
  <img src="doc/assets/xnuva-coin.png" alt="Xnuva XNUV coin" width="160">
</p>

**Xnuva (XNUV)** is an independent Layer-1, Bitcoin-style UTXO blockchain using **RandomX v2 Proof of Work** and **ASERT difficulty adjustment**.

Xnuva Core is derived from the Bitcoin Core codebase, but Xnuva is a separate network with its own genesis block, consensus parameters, monetary policy, addresses, ports and chain history.

Official project website: **https://europazeus.org/**

Project white paper: **[Xnuva Blockchain Project — Technical White Paper](WHITEPAPER.md)**

Historical published client reference: **Xnuva Core v0.1.0**. The current Duprezo alpha is available above.

## ⚠️ Important Scam Warning

As interest in cryptocurrency projects grows, unofficial websites, social-media accounts, marketplaces or individuals may sometimes claim to sell, distribute or represent Xnuva (XNUV).

**Please exercise appropriate caution and always verify information through official project channels.**

The preferred way to obtain XNUV is to **mine it directly through the Xnuva blockchain network**, rather than purchasing coins from unknown individuals or unofficial third-party sellers. Mining allows coins to be obtained through the network's own consensus process without relying on an unknown intermediary.

In particular:

- Be cautious of unsolicited offers to buy or sell XNUV directly.
- Do not assume that a website, exchange, seller or individual is affiliated with the project simply because they use the Xnuva name, logo or branding.
- Never send cryptocurrency or money based solely on a private message, social-media post or unofficial website.
- Never disclose your wallet seed phrase, private keys or passwords to anyone.
- Download wallet and mining software only from this official GitHub repository or other download locations specifically identified by the project.
- Verify announcements, releases and important information against the official project repository and website.
- The project team will never ask for your wallet seed phrase or private keys.

Cryptocurrency transactions are generally irreversible, so taking a few moments to independently verify an offer or communication can provide important protection.

**If you are uncertain whether something is genuine, verify it through the project's official channels before sending funds or providing sensitive information.**

## Mainnet status

XNUV mainnet launched on **6 September 2026**.

- Genesis hash: `0000410149e74469ea857100515f786d4bff7fdaf05863ca1b0948cf8f049f9f`
- Block 1 hash: `c1430034fe105fae719ae896847b26a95b3e896973502ff1cdc5efaac93988a2`
- Immutable launch tag: `xnuva-mainnet-genesis-20260906`
- Immutable launch-source commit: `0d669d42e9810e0f5681d8b315a2bb1711265eb2`

The launch tag is permanent and must not be moved or rewritten.

## Consensus and monetary policy

| Parameter | Xnuva |
| --- | --- |
| Ticker | XNUV |
| Model | Bitcoin-style UTXO |
| Proof of Work | RandomX v2 |
| Block identity | SHA256d |
| Target block time | 120 seconds |
| Difficulty adjustment | ASERT |
| ASERT half-life | 43,200 seconds |
| Genesis subsidy | 0 XNUV |
| Initial block subsidy | 25 XNUV |
| Halving interval | 1,000,000 reward-bearing blocks |
| Coinbase maturity | 100 blocks |
| Amount precision | 8 decimals |
| Smallest denomination | **Prince** |
| 1 Prince | 0.00000001 XNUV |
| `MAX_MONEY` | 50,000,000 XNUV |
| Premine | None |
| Founder/developer allocation | None |
| ICO | None |
| Tail emission | None |
| SegWit | Enabled |
| Taproot | Enabled |

Genesis statement:

> Xnuva begins: an open chain, fair issuance, no privileged allocation.

## Denominations

The smallest indivisible denomination of XNUV is officially named **Prince**.

- **1 Prince = 0.00000001 XNUV**
- **100,000,000 Prince = 1 XNUV**
- The unit name is invariant in normal usage: for example, `1 Prince` and `250 Prince`.

Prince is named in memory of **Prince the American Akita**. The naming is a terminology and display convention only; it does not change XNUV precision, monetary policy, serialized amounts, balances, or consensus rules.

See [Prince — XNUV Atomic Unit](doc/prince-denomination.md).

## Mainnet network identity

- P2P port: **29444**
- RPC port: **29544**
- Local automatic onion-service listener: **29445**
- Bech32 HRP: **xnuva**
- URI scheme: **xnuva:**
- P2P message magic: `e3 fc a7 92`
- Primary public bootstrap node: **84.247.164.62:29444**

Until compiled fixed-seed support is included in a client build, fresh nodes can bootstrap from the public node with:

```ini
addnode=84.247.164.62:29444
```

or at runtime:

```bash
xnuva-cli addnode "84.247.164.62:29444" onetry
```

## Binaries

A normal build produces the Xnuva executables:

- `xnuvad`
- `xnuva-cli`
- `xnuva-qt` (GUI where GUI support is enabled)
- `xnuva-wallet`
- `xnuva-tx`
- `xnuva-util`

The default data directory is `.xnuva` and the primary configuration file is `xnuva.conf`.

## Mining

The repository now includes `miner.sh`, a Linux helper for the built-in Xnuva **RandomX v2** RPC miner.

The node must already be running with RPC enabled. The helper never starts `xnuvad` or `xnuva-qt` automatically. For the GUI, start Xnuva Core with `-server=1`.

In the packaged v0.1.0 layout, `miner.sh` automatically uses `bin/xnuva-cli` and the adjacent `data` directory. It can also use an installed `xnuva-cli` and the default data directory, or explicit environment overrides.

```bash
chmod +x miner.sh

./miner.sh --status
./miner.sh
```

Useful modes:

```bash
./miner.sh --one
./miner.sh --address <xnuva-address>
./miner.sh --one --address <xnuva-address>
```

Continuous mode performs one `generatetoaddress 1 <address>` RPC mining request at a time and rechecks the Xnuva chain identity before the next block. The live tip is intentionally dynamic, so other miners may advance the chain while this miner is running.

The helper verifies both the permanent Xnuva mainnet genesis and the qualified historical checkpoint at height 88. It does **not** require the current tip to remain at height 88.

If no `--address` is supplied, the helper first uses `mining-address.txt` when present. Otherwise, when exactly one wallet is loaded, it creates a new Bech32 mining address and saves that public address locally. `mining-address.txt` is ignored by Git.

On a GNOME desktop, normal continuous mode opens a dedicated **Xnuva RandomX Miner** terminal window so mining activity remains visible. `--status`, `--one` and `--help` stay in the terminal from which they were invoked.

Optional overrides:

```bash
XNUVA_CLI=/path/to/xnuva-cli
XNUVA_DATADIR=/path/to/data
XNUVA_WALLET="wallet name"
```

Coinbase rewards require **100 confirmations** before they become spendable.

## Building from source

Xnuva Core is currently intended primarily for developers and experienced node operators.

### Linux desktop wallet (Qt GUI)

The normal CMake default is a command-line build. To build the desktop wallet, use the dedicated `xnuva-qt` configure preset; it explicitly enables the Qt GUI and disables optional IPC, USDT tracing and QR-code support so those optional dependencies are not required.

On Ubuntu or Debian, install the build and Qt dependencies:

```bash
sudo apt-get update
sudo apt-get install build-essential cmake pkgconf python3 \
  libevent-dev libboost-dev libsqlite3-dev \
  qt6-base-dev qt6-tools-dev qt6-l10n-tools qt6-tools-dev-tools libgl-dev
```

Configure and build the GUI wallet from the repository root:

```bash
cmake --preset xnuva-qt
cmake --build build_xnuva_qt --target bitcoin-qt -j2
```

The resulting executable is `build_xnuva_qt/bin/xnuva-qt`.

### Other build configurations

Xnuva Core also supports the standard CMake build options for command-line nodes and developer builds. See [Unix build notes](doc/build-unix.md) and the [CMake preset list](CMakePresets.json).

Platform-specific build documentation is available in the [doc directory](doc/).

Xnuva Core v0.1.0 is the first qualified client release. Public seed infrastructure and additional platform installers continue as forward Git commits.

## Launch documentation

The exact launch state and immutable chain identity are recorded in:

- [XNUVA-LAUNCH-STATE.md](XNUVA-LAUNCH-STATE.md)
- [XNUVA-MAINNET-LAUNCH.md](XNUVA-MAINNET-LAUNCH.md)
- [XNUVA-POST-LAUNCH.md](XNUVA-POST-LAUNCH.md)

## Branding

The permanent Duprezo Core identity uses an antique-bronze Roman aqueduct and shield emblem, with emerald green. The [currency emblem](doc/assets/duprezo-coin.png) and [wallet splash screen](src/qt/res/icons/xnuva-splash.png) do not embed a version, release stage or seasonal label. The wallet renders its current version and network at runtime.

The historical XNUV coin artwork remains archived at [doc/assets/xnuva-coin.png](doc/assets/xnuva-coin.png). See [artwork provenance and compatibility boundaries](docs/CHRISTMAS_ALPHA_GUI_ARTWORK.md).

## Development policy

Mainnet genesis and the immutable launch tag are historical network anchors and must never be rewritten.

Normal fixes, documentation changes, packaging work and other development continue as new commits on `main`.

Any future consensus change must be introduced as an explicit coordinated network upgrade rather than by rewriting existing chain history.

## License and upstream attribution

Xnuva Core retains the applicable Bitcoin Core copyright notices and is distributed under the terms of the MIT license. See [COPYING](COPYING).

Bitcoin Core provided the upstream codebase from which Xnuva Core was developed. Xnuva is an independent blockchain and is not the Bitcoin network.

## Engineering Standards and Test Records

This project's preservation, modernisation and release-qualification work is documented in the [Golden Standard Cryptocurrency Modernisation Handbook (GSH)](https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation). The handbook is an engineering evidence register, **not** a declaration that a build, network or wallet is release-ready.

- [XNUVA Core and its existing RandomX integration — history, checksums and qualification status](https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation/blob/main/coins/XNUVA/README.md)
- **[Optional node privacy: Tor, SOCKS5 and VPN setup](https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation/blob/main/standards/NODE_PRIVACY_TOR_SOCKS5.md)** — practical guidance for operators. Privacy routing is optional; **Tor v3 compatibility and IP-leak safety have not yet been independently verified for this coin**. Follow version-specific checks before relying on it.
- [Shared RandomX module standards](https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation/blob/main/randomx/README.md) and [completed/outstanding test checklist](https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation/blob/main/randomx/checklist.md)

Tests and results are scoped to their own coin, exact source revision and environment. A PASS for another coin does not establish compatibility here. Follow the GSH's preservation, independent-verification and release-gating rules before any consensus, wallet or network change.

