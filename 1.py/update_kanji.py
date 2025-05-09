#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import sys
from collections import defaultdict

# Mapping zwischen deinen ursprünglichen Kategorien und den Grades im neuen JSON
GRADE_MAP = {
    "1. Klasse":     "1",
    "2. Klasse":     "2",
    "3. Klasse":     "3",
    "4. Klasse":     "4",
    "5. Klasse":     "5",
    "6. Klasse":     "6",
    "Mittelstufe A": "S",
    "Mittelstufe B": "S",
    "Mittelschule C":"S",
}

# Umgekehrtes Mapping: von Grade zurück zu deiner Kategorie
REVERSE_GRADE_MAP = {v: k for k, v in GRADE_MAP.items()}

def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)

def build_updated_map(updated_data):
    """
    Baut ein Dict: Kanji-Zeichen -> Grade (als String "1"…"6" oder "S")
    """
    m = {}
    for grade, entries in updated_data.items():
        for e in entries:
            char = e.get("Kanji")
            if char:
                m[char] = grade
    return m

def main(orig_path, updated_path, output_path):
    # 1) JSONs einlesen
    original = load_json(orig_path)
    updated  = load_json(updated_path)

    # 2) Mapping aus updated_kanji.json bauen
    updated_map = build_updated_map(updated)

    missing = []
    moved   = []

    # 3) Durch alle Kanji in original prüfen
    for orig_class, entries in original.items():
        for e in entries:
            char = e.get("Kanji")
            if char not in updated_map:
                # 3.1) komplett verschwunden
                missing.append(char)
            else:
                new_grade      = updated_map[char]
                orig_grade_code = GRADE_MAP.get(orig_class)
                if orig_grade_code != new_grade:
                    # 3.2) Schuljahr hat sich geändert
                    new_class = REVERSE_GRADE_MAP[new_grade]
                    moved.append((char, orig_class, new_class))

    # 4) Ergebnis in die Console
    if missing:
        print("Die folgenden Kanji sind NICHT mehr in updated_kanji.json enthalten:")
        for c in missing:
            print(f"  – {c}")
    else:
        print("Keine fehlenden Kanji gefunden.")

    if moved:
        print("\nDie folgenden Kanji haben ihr Schuljahr geändert:")
        for c, old, new in moved:
            print(f"  – {c}: {old} → {new}")
    else:
        print("\nKeine Kanji mit geändertem Schuljahr gefunden.")

    # 5) Data rebuild: nur vorhandene Kanji übernehmen, in korrekte Kategorie verschieben
    new_data = {cls: [] for cls in original.keys()}
    for orig_class, entries in original.items():
        for e in entries:
            char = e.get("Kanji")
            if char in updated_map:
                target_class = REVERSE_GRADE_MAP[updated_map[char]]
                new_data.setdefault(target_class, []).append(e)

    # 6) In output_path speichern (standardmäßig überschreibt es orig_path)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)

    print(f"\nAktualisierte Daten geschrieben nach: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python update_kanji.py kanji.json updated_kanji.json [output.json]")
        sys.exit(1)

    orig_file   = sys.argv[1]
    updated_file= sys.argv[2]
    # Wenn kein drittes Argument, wird kanji.json überschrieben
    out_file    = sys.argv[3] if len(sys.argv) > 3 else orig_file

    main(orig_file, updated_file, out_file)