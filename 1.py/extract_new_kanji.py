#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import sys
from collections import defaultdict

# Mapping deiner ursprünglichen Kategorien nach Grade-Codes und zurück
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
REVERSE_GRADE_MAP = {v: k for k, v in GRADE_MAP.items()}

def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)

def main(updated_path, existing_path, output_path):
    # 1) Dateien einlesen
    updated  = load_json(updated_path)
    existing = load_json(existing_path)

    # 2) Set aller bereits in kanji_neu.json vorhandenen Kanji
    existing_kanji = {
        entry["Kanji"]
        for entries in existing.values()
        for entry in entries
        if "Kanji" in entry
    }

    # 3) Neue Kanji pro Grade-Code sammeln
    new_by_grade = defaultdict(list)
    for grade_code, entries in updated.items():
        for e in entries:
            k = e.get("Kanji")
            if k and k not in existing_kanji:
                # nur das Kanji-Feld mitnehmen
                new_by_grade[grade_code].append({"Kanji": k})

    # 4) Grade-Codes zurück auf Kategorienamen mappen
    output = {}
    for grade_code, kanji_list in new_by_grade.items():
        class_name = REVERSE_GRADE_MAP.get(grade_code, grade_code)
        output[class_name] = kanji_list

    # 5) Als JSON speichern
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Fertig! Neue Kanji geschrieben nach: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python find_new_kanji.py updated_kanji.json kanji_neu.json neue_kanji.json")
        sys.exit(1)

    _, updated_path, existing_path, output_path = sys.argv
    main(updated_path, existing_path, output_path)