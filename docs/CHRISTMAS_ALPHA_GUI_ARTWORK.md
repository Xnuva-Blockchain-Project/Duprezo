# Duprezo permanent release artwork — DPZ-REL-01A

15 December 2026. Based on `e321d18a591bbfa526237ae560caca775fa3bad6`.

The owner approved the permanent, non-seasonal splash design. The matching application emblem was created for this identity. Original AI-generated artwork, inspired by a Roman bronze dupondius, aqueduct and shield. The splash contains only the permanent Duprezo Core and DPZE identities. The existing renderer overlays actual software version, network and startup progress at runtime. The bottom-left dark region is reserved for this purpose.

- Splash master: 1671 × 941, SHA-256 `f57278e2af7d37119885d8dbde4b1c98963960dddd370c6e2e1b67d80148174d`.
- Emblem master: 1254 × 1254 transparent PNG, SHA-256 `2ac36a70491aae5c96b90ed01e88110e3c98610a42dcb6ac88b243b40858f5f9`.
- Splash resource: 960 × 540 logical canvas, RGB PNG.
- Qt application icon and Linux desktop pixmaps: RGBA PNG.
- Windows ICOs: 16, 24, 32, 48, 64, 128 and 256 px; testnet and signet variants have separate colour treatments. The Qt network tint wraps hue around the full colour circle and retains the original alpha.
- macOS ICNS: 16, 32, 64, 128, 256, 512 and 1024 px PNG chunks, including Retina representation. Bundle display name is Duprezo Core.
- Documentation emblem: 512 × 512 RGBA PNG.

## Resource checksum manifest

```text
82375465bc09144c35ebe37852a3f0f211bfeb289185ec92faf1062b912554fe  doc/assets/duprezo-coin.png
adda7de171d35f2bf38e8e36ffc3c308f23927841da3d633592bcd581d1d79bf  share/pixmaps/bitcoin.ico
f33a2d0e918b1cc5b4f14abb10b3e4c4b1ef86a3b5417acb3f98cff80d658264  share/pixmaps/bitcoin128.png
da8c7f7f36bf050db7154a23ac33ad30b906b1fbc4e78ecf3f84573c219dc697  share/pixmaps/bitcoin16.png
82c9f0c31c1143f82829cc0a5b6ba3ab5e00ddc35f7b97f1828e902be42ad0cd  share/pixmaps/bitcoin256.png
d1a183f965b49e6f27cf8b54afa74c92adac34f77d764772685853796bf2e438  share/pixmaps/bitcoin32.png
9b691a5a180a474bbd25369a5042815145a48de1d65294b90b0646b4a2f957fc  share/pixmaps/bitcoin64.png
bae9f8d97a0c2df240bde9dee8a226f8d46374fc359b88e16f86b5496d6f85db  src/qt/res/icons/bitcoin.icns
adda7de171d35f2bf38e8e36ffc3c308f23927841da3d633592bcd581d1d79bf  src/qt/res/icons/bitcoin.ico
82c9f0c31c1143f82829cc0a5b6ba3ab5e00ddc35f7b97f1828e902be42ad0cd  src/qt/res/icons/bitcoin.png
3ffd501b9c1f11c788798593bddcff6cfb6e17ca997bebb1f00b3d0b13ee2a8b  src/qt/res/icons/bitcoin_signet.ico
8cec1d022e92ccfbee51bed6ea2d1504588d5615e35027d590f9b9e4a3035802  src/qt/res/icons/bitcoin_testnet.ico
d4777cd27bb0d423336b2f84ebc83540335f1ef2ebf1ef0e9af2709c69260b48  src/qt/res/icons/xnuva-splash.png
```

The historical XNUV artwork remains unchanged. Resource filenames, resource aliases, old executable metadata identifiers, Qt settings/application identities, legacy macOS bundle identifier and executable, payment URI, data directory, IPC identity, address prefixes and user agent are deliberately retained. The existing historical macOS deployment tool explicitly uses Bitcoin-Qt as a compatibility executable name; correct executable and dependency layout for the new portable Duprezo release must be verified separately. No consensus, monetary, wallet or activation changes are included.

## Evidence boundary

All 13 derived image files were decoded and format-checked locally; PNG dimensions and transparency, ICO sizes and ICNS representations were inspected. Exact Git blob hashes were checked when uploading. Native GUI, actual splash overlays, translated interface, Windows and macOS package execution have not yet been qualified; include targeted checks in the next consolidated candidate. This is a staging commit, not a build or release acceptance. Dedicated alpha builds are deferred until integration is consolidated.
