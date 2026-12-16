# DPZ-REL-01B — Duprezo presentation and localisation reconciliation

15 December 2026. Parent: `bc8f8102b3bba645dd1eba261cb335fd980382e1` (permanent artwork).

## Corrected presentation

The exact parent was scanned across 169 presentation, Qt, localisation and packaging files. The follow-up corrects the inherited first-run Bitcoin/2009 history statement using the network-neutral Aurzola/Denzuve first-run format; historical chain identity is not changed. Wallet address book, sending, receiving, message signing, invalid-address warnings and payment-URI error descriptions now refer to Duprezo. Static amount previews and form placeholders use DPZE; example balances are zero on the overview form. GUI help now reports the actual launched executable rather than a hardcoded Bitcoin program name. Linux autostart display text, the legacy installer URL-handler description, macOS App Nap display reason and the core relative-datadir warning are also corrected.

The literal payment protocol `xnuva:` and historical address encodings remain valid and are intentionally displayed when discussing payment links. Historical data paths, configuration, wallet settings keys, QSettings/IPC IDs, launch and historical attribution, peer user agent, currency arithmetic, all chain parameters and module pins retain their existing values. Windows startup shortcut and Linux autostart **file names** remain unchanged; migrating those names safely (including a possible conflict with other Bitcoin-derived clients) is separate from correcting the display label. Do not remove or rename a legacy shortcut without proving ownership and handling recovery. The existing historical macOS deployment path and portable bundle packaging still require their planned qualification.

## Localisation

The pinned Localisation module `e78d15a0db30585363ff8e4363e07c20d72c1c45` is unchanged. Its existing module resource remains the main translation catalogue. It does not accept reviewed coin-specific overlays directly and deliberately discards stale translations for migrated keys. The small Duprezo extension adds only 21 corrected presentation keys, with German, Spanish, French and Italian translations (84 translated entries). English uses corrected source text. The English source inventory follows the new keys, removing stale equivalent entries. This does not replace or fork the shared catalogue or change native inherited translation files. The overlay is loaded after the default translators for the selected base/region language; other keys fall through to the existing localisation implementation. Both initial language setup and network-specific re-initialisation reload the overlay.

## Targeted source and catalogue verification

- PASS: all 25 existing shared module template mappings retained in the active inventory.
- PASS: 21 corrected source/inventory keys match the actual Qt source or UI files exactly.
- PASS: each of four translated catalogues contains all 21 keys, with no empty translations, duplicate keys or changed placeholders.
- PASS: every modified Qt form parses as XML; stale XNUV balance placeholders are gone.
- PASS: the four new TS files compile with the locally available Qt 5.15.15 lrelease; 84 entries round-trip exactly through lconvert. This is a catalogue-format and content check only, not native Qt 6 release qualification.
- Inventory delta: 21 added keys, 16 removed stale keys.
- Native Qt 6 CMake resource integration, translator priority and actual application rendering still require the next consolidated Ubuntu/Windows/macOS build and runtime checks. Translations are engineering drafts and have not been independently reviewed by native-language specialists.

No mainnet operations, release publication, consensus or activation changes are authorised by this presentation commit. Do not trigger final cross-platform compilation until the complete alpha candidate is consolidated.
