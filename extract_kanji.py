#!/usr/bin/env python3
import json
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python extract_kanji.py input.json")
        sys.exit(1)

    input_file = sys.argv[1]

    # Lade die JSON-Datei (erwartet wird eine Liste von Dictionaries)
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Fehler beim Laden der Datei {input_file}: {e}")
        sys.exit(1)

    # Extrahiere das "Kanji"-Feld aus jedem Eintrag
    kanji_list = []
    for entry in data:
        if "Kanji" in entry:
            kanji_list.append(entry["Kanji"])
        else:
            print("Warnung: Ein Eintrag ohne 'Kanji'-Feld wurde gefunden:", entry)

    # Fasse alle Kanji zu einer einzigen Zeichenkette zusammen
    output_line = "".join(kanji_list)
    print(output_line)

if __name__ == '__main__':
    main()