#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sortiert 'neue_kanji.json' unabhängig vom exakten Layout (Array, lose
Objektliste oder JSON‑Lines) und schreibt 'neue_kanji_sorted.json'.
"""

import json
from pathlib import Path
from typing import List, Dict

DATEI = Path("neue_kanji.json")


def lade_kanji(datei: Path) -> List[Dict]:
    """Versucht mehrere Lade‑Strategien, bis eine klappt."""
    try:
        with datei.open(encoding="utf-8") as fp:
            return json.load(fp)                       # 1) korrektes Array
    except json.JSONDecodeError:
        pass

    text = datei.read_text(encoding="utf-8").strip()

    # 2) Mehrere Objekte mit Kommata, aber ohne []‑Klammern
    if text.startswith("{") and text.count("{") > 1 and not text.startswith("["):
        try:
            text_wrapped = "[" + text.rstrip(",\n\r\t ") + "]"
            return json.loads(text_wrapped)
        except json.JSONDecodeError:
            pass

    # 3) JSON‑Lines oder sonstige Zeilen‑/Komma­trennung
    eintraege: List[Dict] = []
    for zeile in text.splitlines():
        zeile = zeile.strip().rstrip(",")           # evtl. End‑Komma weg
        if not zeile:
            continue
        eintraege.append(json.loads(zeile))
    if not eintraege:                               # Safety‑Net
        raise ValueError(
            "Konnte die Datei nicht als gültiges JSON interpretieren – "
            "bitte Format prüfen."
        )
    return eintraege


def kategorie_schluessel(eintrag: Dict) -> tuple[int, ...]:
    erste_kat = eintrag["Kategorien"][0]
    nummern = erste_kat.split(maxsplit=1)[0]        # "1.8.1"
    return tuple(int(n) for n in nummern.split("."))


def main() -> None:
    if not DATEI.exists():
        raise FileNotFoundError(f"{DATEI} nicht gefunden!")

    daten = lade_kanji(DATEI)
    daten_sortiert = sorted(daten, key=kategorie_schluessel)

    ziel = DATEI.with_name("neue_kanji_sorted.json")
    ziel.write_text(json.dumps(daten_sortiert, ensure_ascii=False, indent=4), encoding="utf-8")

    print(f"✓ Sortiert in '{ziel}' gespeichert ({len(daten_sortiert)} Einträge).")


if __name__ == "__main__":
    main()