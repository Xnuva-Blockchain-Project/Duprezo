# DPZ-REL-02 — Consolidated engineering staging

Status: engineering draft only, not a release or activation candidate.
Base: a943f32df3fe229f25c460135b33870826bda80b (reviewed branding).
Owner decision, 16 December 2026: an explicitly disclosed scheduled-activation experimental alpha is acceptable; operational Quantum Shield qualification remains a final production requirement. The existing height of 18,000 is preserved in this draft. A new forward-only boundary requires the separate expedited network-readiness decision; do not build or publish from this draft as an approved release.

## Changes prepared
- Isolate Linux and Windows per-network autostart entries using the Duprezo name. No legacy Bitcoin-named entries are inspected, migrated or deleted.
- Add opt-in native Qt regression coverage on disposable runners for enable, disable and Reset Options, preserving unrelated and other-network entries.
- Inherit the portable macOS packaging procedure from Denzuve 7b5ce216abba8ebfc0af8bda6c1a51d32dda59ec and native Windows package startup checks from Numoneta 5f8d185b33bfabe73dc170626d0c320155685c1d. Adapt the program names, bundle metadata, permanent icon, and artifact provenance to Duprezo.
- Exercise the real Qt6 GUI help text in German, Spanish, French, Italian and English.
- Retain the previously successful dedicated build's pinned OpenSSL 3.5.10, Cap'n Proto 1.5.0 and wallet-enabled configuration; test runtime packages natively. Use explicit targeted release qualification rather than the incompatible upstream broad CI configurations. The earlier sanitizer configuration failure is not a sanitizer pass; actual compiler/sanitizer findings, if present, must be reconciled. No unrelated lint or unsupported platform lanes are claimed qualified.

## Validation status
Python AST, workflow YAML and Bash block syntax parsed locally; C++ compilation and native package tests remain unexecuted. No existing chain parameters, wallet storage, mining implementation, data directory, addresses, or URI identifiers are modified by this draft.

The preserved e321d18a591bbfa526237ae560caca775fa3bad6 Ubuntu package independently discovered the historical network and reached the canonical 8,671 anchor with full validation, as observed during the owner-run preflight. A verified disposable historical SQLite descriptor wallet was opened successfully; the rescan and accounting comparison remain subject to evidence. Earlier T620 95fad25fe107d28691efb1bfc3d1ea7afe973b13 native results are not identical-source final qualification. The inherited regtest UTXO snapshot tests assume supported snapshots, but chain parameters deliberately define none; the historic Qt wallet assertion still needs specific reconciliation.

Before freezing and compiling one final candidate, obtain the fresh shared tip and cadence, historical reserved-output compatibility evidence, miner/validator coordination and release boundary approval. Do not modify historical consensus rules to pass unrelated fixtures. Do not release before the exact final candidate is reviewed and qualified.
