#!/usr/bin/env python3
"""Exercise the real Qt6 GUI's translation-loading order, not a synthetic QM."""
from pathlib import Path
import os
import subprocess
import sys
from xml.etree import ElementTree

exe, evidence = map(lambda path: Path(path).resolve(), sys.argv[1:])
repo = Path(__file__).resolve().parents[2]
source = "It combines the core node with a user-friendly interface for wallet management, transaction history, and network statistics."
expected = {}
for language in ("de", "es", "fr", "it"):
    tree = ElementTree.parse(repo / "localisation" / "branding" / f"{language}.ts")
    message = next(m for m in tree.findall(".//message") if m.findtext("source") == source)
    expected[language] = message.findtext("translation")
expected["en"] = source
env = dict(os.environ, QT_QPA_PLATFORM="offscreen")
for language, sentence in expected.items():
    locale = {"de": "de_DE", "es": "es_ES", "fr": "fr_FR", "it": "it_IT", "en": "en_US"}[language]
    result = subprocess.run([str(exe), "--help", "-lang=" + locale], env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            timeout=30, check=True)
    (evidence / f"gui-help-{locale}.txt").write_text(result.stdout, encoding="utf-8")
    if sentence not in result.stdout:
        raise RuntimeError(f"Expected branding translation not loaded: {locale}")
    print(f"PASS: Qt6 GUI branding translation {locale}")
