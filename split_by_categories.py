#!/usr/bin/env python3
import json
import sys
import os
import re

def sanitize_filename(s):
    """
    Erzeugt aus einem beliebigen String einen Dateinamen, indem alle
    Zeichen, die nicht alphanumerisch oder _ bzw. - sind, durch Unterstriche ersetzt werden.
    """
    return re.sub(r'[^\w\-]', '_', s)

def main():
    if len(sys.argv) < 2:
        print("Usage: python split_by_category.py input.json [output_dir]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) >= 3 else "."

    # Lese die JSON-Datei ein
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Fehler beim Einlesen der JSON-Datei {input_file}: {e}")
        sys.exit(1)

    # Erstelle das Ausgabeverzeichnis, falls es noch nicht existiert
    os.makedirs(output_dir, exist_ok=True)

    # Dictionary, in dem der Schlüssel die Kategorie und der Wert
    # die Liste aller Einträge ist, die diese Kategorie enthalten.
    categories_dict = {}

    # Durchlaufe alle Einträge in der JSON-Datei.
    # Wir gehen hier davon aus, dass data eine Liste von Dictionaries ist.
    for entry in data:
        if "Kategorien" in entry:
            for category in entry["Kategorien"]:
                if category not in categories_dict:
                    categories_dict[category] = []
                categories_dict[category].append(entry)
        else:
            print("Warnung: Ein Eintrag ohne 'Kategorien'-Feld gefunden:", entry)

    # Schreibe für jede gefundene Kategorie eine eigene JSON-Datei.
    for category, entries in categories_dict.items():
        # Erzeuge einen sicheren Dateinamen
        filename = sanitize_filename(category) + ".json"
        filepath = os.path.join(output_dir, filename)
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(entries, f, ensure_ascii=False, indent=2)
            print(f"Datei erstellt: {filepath}")
        except Exception as e:
            print(f"Fehler beim Schreiben der Datei {filepath}: {e}")

if __name__ == '__main__':
    main()