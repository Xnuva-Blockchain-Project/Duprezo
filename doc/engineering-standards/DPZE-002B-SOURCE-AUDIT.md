# DPZE-002B — Inherited source and repair audit
Date: 2026-11-29
Status: PARTIAL — static evidence only; no runtime qualification.
Original baseline: a055ca1d9d128aaa6809e470514a181354b6c848
Engineering branch before this report: d8e0a9047ef494c0e961700c90ce3b46247a9039.

## Protected source inventory (Git blob SHA-1)
| Path | Blob |
|---|---|
| src/kernel/chainparams.cpp | 70d83f48608a6b20ee72d235e5e762294dc30d4d |
| src/chainparamsbase.cpp | 56ea09f6f71751f095a02e4139254689c66d0ed8 |
| src/consensus/amount.h | 3d3568644d4bda9e6afddc726aded640531c387e |
| src/consensus/consensus.h | 71b5fe2468d97eba3d8d83ad15acad6018ab856c |
| src/validation.cpp | ea7fb5c485bcfea3f7072b3118ca41de37c384fd |
| src/pow.cpp | 7855aa3416ffaf3bc49229a002ca34c281cbb2a6 |
| src/xnuva/randomx.h | 9e31e780ca06e8f47d31046bb1ff912040b9073f |
| src/xnuva/randomx.cpp | 5d25f74d7c5bc3227ea54c3fff87662f1189f5c2 |
| src/xnuva/randomx_context.cpp | 4f20fbdd01b83df311d72529b587e350920c8473 |
| src/xnuva/pow_validation.cpp | d53862ac8a7a0f1fb2b100975fb8b673b90942fd |
| src/primitives/block.cpp | dfeed29575cc6e219985806ba5909f8b6a50082e |
| src/common/signmessage.cpp | a86310e1d49f9fe09684d5983f2c2fe3d8a2e2b6 |
| src/rpc/mining.cpp | 3b6ddfaca2f6dd73f877711b53273e387e324ec7 |
| miner.sh | a730723b472b6678f246953af30b5e96c89dc34e |
| src/randomx/CMakeLists.txt | 3d34e2fe8c206af2fe09f52b5a1349cf64e958b6 |
| src/bench/CMakeLists.txt | ee2c36be364b75f1453942c906ba1623bbc95df8 |
| src/bench/xnuva_randomx_startup.cpp | 28c9897188de548250392fae1e612b045c7367a5 |

## Static findings
- Mainnet genesis 0000410149e74469ea857100515f786d4bff7fdaf05863ca1b0948cf8f049f9f, zero genesis reward, OP_RETURN genesis output; preserve launch anchor.
- Mainnet spacing 120 seconds, ASERT half-life 43200 seconds, genesis-anchored difficulty.
- Subsidy begins at height 1, initial 25 coins, interval 1000000 reward-bearing blocks; MAX_MONEY 50000000 coins and maturity 100 blocks. MAX_MONEY is not by itself proof of cumulative issuance; boundary and historical accounting tests required.
- SegWit height zero and Taproot always active. Preserve all existing address types.
- P2P 29444, RPC 29544, magic e3 fc a7 92, HRP xnuva, base58 prefixes 75/76/203, extended key prefixes 02777211/02777226.
- Signed-message domain Bitcoin Signed Message followed by newline is cryptographic compatibility data, not cosmetic branding.
- RandomX v2 uses 2048-block seed epochs and lag 64; existing formula changes seed at candidate height 2113. Preserve exact boundary and branch-context seed resolution, 80-byte header serialization, SHA256d identifier, digest and target comparison. Genesis is deliberate SHA256d PoW exception.
- CMake documents vendored RandomX v2.0.1 archive under src/randomx. Exact upstream commit and full tree equivalence still require verification.
- Mining RPC compares optimized and consensus digest before searching, validates final solution before submission; miner.sh checks mainnet genesis. Nonce maximum boundary merits targeted test; not classified as confirmed defect.
- Historical performance repair three blobs match baseline (see DPZE-002A and inventory above). No wholesale merge.
- Existing denomination Prince, inherited Bitcoin build target names and RPC terminology require controlled branding review; preserve internal compatibility and upstream attribution.

## Translation exact blob comparison — batch 1
Compared baseline with reference/xnuva/ui/xnuva-core-rebranding-20261119. All six pairs identical:
| Catalogue | Shared blob |
|---|---|
| bitcoin_am.ts | a0cf5098d2c8f36d71cdadc08e15683ac1e8b4d9 |
| bitcoin_ast_ES.ts | 76d89ca113a3fa0ae0c73857e25ed912d7db3d9a |
| bitcoin_az.ts | 91d49694eca56237c9da9df1533f7b06ecdfb861 |
| bitcoin_az@latin.ts | d82e2a5f4f76def684ede8b5c36c60a9945a8319 |
| bitcoin_be.ts | e2cdceecaed10349d50c1b6d26df94d2d9b7a79c |
| bitcoin_bg.ts | bcfa5def3bf842fb2a58b8573a057de65dec84ce |

Earlier handover records askpassphrasedialog.cpp and bitcoin_br.ts as exact matches. Remaining catalogues outstanding. Emergency branch has overlapping branding and performance changes; remaining exact comparisons not complete.

## Outstanding
Complete translation and emergency-branch comparison; inspect ancestor mining/security repairs in full; verify RandomX upstream provenance and shared-engine compatibility; audit wallet and RPC integration, remaining network parameters and historical chain identity; expand inventory and classify defects before executable changes. No mainnet activation, production migration, compilation or runtime PASS claimed. Preserve baseline; do not merge historical branches indiscriminately.

## Additional static evidence — batch 2
All six further translation pairs match exactly against the historical branding branch:
| Catalogue | Shared blob |
|---|---|
| bitcoin_bs.ts | 706b4722b0ef5aaa5e942147d92446ccdf5ebf0f |
| bitcoin_ca.ts | 5204505f8e783db90b60040a414801f79016b11e |
| bitcoin_cmn.ts | 6cd9dcebba402912d0a11a767fce43a3b7e94e7d |
| bitcoin_cs.ts | 0cdfa6918eb4eaa6955cbc09d49fac12aa0c4164 |
| bitcoin_cy.ts | c34b7d54479e0ab1ee09d0fe75eddb395593dc61 |
| bitcoin_da.ts | ed546e1c3573958d89ab5c98f8d3e2a2a735c9c2 |

### RandomX additional protected inventory
| Path | Blob |
|---|---|
| src/xnuva/randomx_seed_tracker.cpp | 03d529b44f34e3e2f17e6b3f66e22595679bba42 |
| src/xnuva/randomx_context.h | c404a2d19cc168e1070047681a86cc3c411f42a3 |
| src/xnuva/pow_validation.h | c7ca63250c7f821813bc8c91a7743a949cf87829 |
| src/randomx/src/randomx.h | 6307698318c167ce2fd648de93adae5a2c776f34 |
| src/randomx/LICENSE | b1572ae82433af4b6985acc80f8fdc7c8d1768b4 |

- Sequential unindexed header tracker binds candidate ancestry to the accepted tip, records pending epoch seeds and refuses silent pending-state loss. Preserve this interface independently of indexed validation.
- Validation cache is keyed by seed height AND block ID, with isolated VM per hash; mining VM is dedicated and sequential. Shared engine must preserve thread ownership and lifetime semantics.
- Missing seed context is distinct from invalid proof; allocation failure is a local resource error and must not be converted to invalid peer work.
- Vendored header exposes V2 flag 128 and 32-byte hash output. Preserve upstream BSD-style licence notices and attribution in binary distributions. Exact upstream commit and full vendor tree comparison remain outstanding.
- No production dependency substitution before byte-level equivalence and historical replay. Static audit remains partial.
