#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_kanji_json.py
-------------------
Prüft eine Kanji‑Datei auf

1. **gültige JSON‑Syntax** – inkl. exakter Fehlerzeile/‑spalte
2. **Pflichtfelder & Datentypen** in jedem Eintrag
3. **Kategorie‑Nummernformat** (z. B. `1.4.5`)

Aufruf:
    python check_kanji_json.py [pfad/zur/datei.json]

Ohne Argument prüft das Script standardmäßig 'neue_kanji.json'.
"""

from __future__ import annotations
import json
import re
import sys
from pathlib import Path
from typing import List, Dict, Any

CATEGORY_RE = re.compile(r"^\d+(?:\.\d+)*$")  # akzeptiert 1.2.3.4 ...

# ---------------------------------------------------------------------------

def show_decode_error(path: Path, err: json.JSONDecodeError) -> None:
    """Gibt Fehlermeldung plus Problemzeile mit ↑‑Markierung aus."""
    print(f"\n❌  JSON‑Fehler in «{path}»: {err.msg} "
          f"(Zeile {err.lineno}, Spalte {err.colno})", file=sys.stderr)

    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if 1 <= err.lineno <= len(lines):
        faulty = lines[err.lineno - 1]
        pointer = " " * (err.colno - 1) + "↑"
        print(f"   {faulty}\n   {pointer}", file=sys.stderr)

# ---------------------------------------------------------------------------

def validate_entry(idx: int, entry: Dict[str, Any]) -> List[str]:
    """Liefert eine Liste aller Integritätsfehler im Eintrag `idx`."""
    errors: List[str] = []

    # Erforderliche Schlüssel + erwarteter Typ
    required: dict[str, type] = {
        "Kanji": str,
        "Bedeutung": str,
        "Kun-Lesungen": list,
        "On-Lesungen": list,
        "Kategorien": list,
    }

    for key, _type in required.items():
        if key not in entry:
            errors.append(f"Schlüssel «{key}» fehlt")
            continue
        if not isinstance(entry[key], _type):
            errors.append(f"«{key}» ist nicht vom Typ {_type.__name__}")

    # Kategorie‑Nummer prüfen
    if "Kategorien" in entry and isinstance(entry["Kategorien"], list):
        if not entry["Kategorien"]:
            errors.append("«Kategorien» ist leer")
        else:
            number = entry["Kategorien"][0].split(maxsplit=1)[0]
            if not CATEGORY_RE.fullmatch(number):
                errors.append(f"ungültiges Kategorienummernformat: {number!r}")

    return errors

# ---------------------------------------------------------------------------

def main(file_path: str | None = None) -> None:
    path = Path(file_path or "neue_kanji.json")

    if not path.exists():
        sys.exit(f"❌  Datei «{path}» nicht gefunden.")

    # ---------- 1 | Syntax‑Check ------------------------------------------
    try:
        with path.open(encoding="utf-8") as fh:
            data = json.load(fh)
    except json.JSONDecodeError as err:
        show_decode_error(path, err)
        sys.exit(1)

    # ---------- 2 | Strukturelle Checks -----------------------------------
    if not isinstance(data, list):
        sys.exit("❌  Oberstes JSON‑Element ist kein Array (Liste).")

    all_ok = True
    for idx, entry in enumerate(data, 1):
        if not isinstance(entry, dict):
            print(f"❌  Eintrag {idx}: erwartet Objekt, "
                  f"gefunden {type(entry).__name__}", file=sys.stderr)
            all_ok = False
            continue

        problems = validate_entry(idx, entry)
        if problems:
            all_ok = False
            joined = "; ".join(problems)
            kanji = entry.get("Kanji", "?")
            print(f"❌  Eintrag {idx} ({kanji}): {joined}", file=sys.stderr)

    if all_ok:
        print("✅  Alles in Ordnung – keine Probleme gefunden.")

# ---------------------------------------------------------------------------

if __name__ == "__main__":
    main(*(sys.argv[1:] or []))