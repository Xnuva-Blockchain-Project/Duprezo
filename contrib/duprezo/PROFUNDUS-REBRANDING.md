# Duprezo Profundus — Aurzola reference reconciliation

Reference: Aurzola `20fb6063a59fafa989847276bceb522b8d6c82af`.
Duprezo baseline: `8d930c31516c1dd1750ca00e473356f238a982ec`.
Denzuve supplies the independently discovered wallet link correction, not
the architectural reference. No new protocol, monetary or activation
policy is authorised by this migration.

R1A: nine canonical core archives, legacy aliases and optional legacy archive
filenames. R1B: twelve native entry point relocations and ten canonical
executable targets with historical build component handles. R2A: five
canonical Qt source/header pairs, retaining old header includes as wrappers.
R2B: neutral generated headers and RandomX adapter target identity; the
existing pinned vendor and shared engine implementation are retained.

Keep the Duprezo manifest, P2P user-agent compatibility, consensus parameters,
historical chain data and existing executable-name option. The protected
wallet utility must link both canonical wallet and node archives, with
Quantum Shield and native mining enabled. Compile and link verification is
mandatory; no qualification pass is implied by this document.

Remaining: reconcile source-root layout, native PoW path/namespace differences,
desktop assets, generated manuals and packaging, documentation and the full
configured preflight; verify all changed build consumers once. Do not replace
Duprezo's production proof verification with another coin's implementation.

## R3A — PoW paths

Nine native PoW source/header blobs relocated without edits: hashing and cache
ownership under `src/crypto/pow/`, contextual validation and sequential seed
tracking under `src/consensus/pow/`. Existing headers forward to canonical paths.
No algorithm, namespace or public symbol changes in this batch. Duprezo's
post-genesis RandomX, 2048-block epoch and 64-block lag remain unchanged.
Qualification compares both historical protected paths and exact pre-rebranding
blobs at the new locations. Full namespace consumer audit remains pending.

## R3B1 — canonical namespaces

The native RandomX hashing/context implementation now uses `xnuva::pow`;
contextual validation and sequential seed tracking use `xnuva::consensus_pow`.
Canonical headers and implementation includes follow Aurzola's directory
conventions. Existing public internal source names are explicit compatibility
using declarations (the shared adapter uses a namespace alias). No algorithm,
seed arithmetic, target comparison, cache logic or production call site is
changed. Historical equivalence guards now check the pre-relocation historical
blobs and exact reviewed canonical namespace substitutions. Compatibility
headers remain until the checkout-wide consumer audit and compilation pass.

## R3B2A — first consumer migration

Native CPU mining, block storage and five existing PoW test translation units
now use the canonical include paths and namespace names. These changes are
identifier/include substitutions only; test expectations, mining algorithms,
consensus parameters and module pins are unchanged. Protected validation,
RPC mining and benchmark consumers remain for exact-identity guard review.
Compatibility aliases and forwarding headers remain pending a checkout-wide
consumer audit and compilation. This is not a T620 qualification pass.

## R3B2B — protected consumers

Validation, RPC mining and the native RandomX startup benchmark use canonical
PoW paths and namespaces. The substitutions are reversible to the exact
pre-cleanup blobs, with no algorithm or test-vector changes. The source
qualification gate and consensus-equivalence workflow retain exact old and
new identities; RPC mining and benchmark also retain the historical baseline
comparison. Older foundation/localisation workflows retain their original
historical gates and are not current release qualification evidence. Full
consumer audit, alias removal and production compilation remain outstanding.

## R3C1 — remaining known consumers and fail-closed audit

Peer-to-peer block processing and the three native mining/validation test helpers
now use canonical PoW namespaces and includes. The source qualifier runs a
tracked native/build-source consumer scan before configuration or compilation.
No full checkout scan or compiler execution is claimed by this commit.
Forwarding headers and aliases remain until the audit passes and the final
alias-free candidate is compiled. Do not treat this as release qualification.
