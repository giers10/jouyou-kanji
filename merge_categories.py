#!/usr/bin/env python3
import json
import sys

def main():
    if len(sys.argv) < 3 or len(sys.argv) > 4:
        print("Usage: python merge_categories_nested.py <first.json> <second.json> [output.json]")
        sys.exit(1)

    first_file = sys.argv[1]   # enthält eine Liste von Objekten
    second_file = sys.argv[2]  # enthält ein Dictionary, dessen Values Listen sind
    output_file = sys.argv[3] if len(sys.argv) == 4 else "merged.json"

    # 1) Laden beider Dateien
    try:
        with open(first_file, 'r', encoding='utf-8') as f1:
            data_first = json.load(f1)
        with open(second_file, 'r', encoding='utf-8') as f2:
            data_second = json.load(f2)
    except Exception as e:
        print(f"Fehler beim Laden der JSON-Dateien: {e}")
        sys.exit(1)

    # 2) Aus data_first eine Lookup-Tabelle erzeugen (Schlüssel = 'Kanji')
    lookup_first = {}
    if not isinstance(data_first, list):
        print("Erwartet: Erste JSON-Datei ist eine Liste von Objekten.")
        sys.exit(1)

    for obj in data_first:
        kanji_value = obj.get("Kanji")
        if kanji_value:
            lookup_first[kanji_value] = obj

    # 3) Die zweite Datei ist ein Dictionary, dessen Keys z. B. "Mittelschule B", "Mittelschule C" sein können
    if not isinstance(data_second, dict):
        print("Erwartet: Zweite JSON-Datei ist ein Dictionary, dessen Values Listen sind.")
        sys.exit(1)

    # 4) Durchlaufe das Dictionary, z. B. { "Mittelschule B": [...], "Mittelschule C": [...] }
    for top_key, entries in data_second.items():
        # Falls der Wert wirklich eine Liste von Objekten ist
        if isinstance(entries, list):
            for obj2 in entries:
                # Prüfen, ob "Kanji" drin steckt
                kanji_val = obj2.get("Kanji")
                if kanji_val and kanji_val in lookup_first:
                    obj1 = lookup_first[kanji_val]

                    cat1 = obj1.get("Kategorien")
                    cat2 = obj2.get("Kategorien")

                    # Kategorien nur überschreiben, wenn sie unterschiedlich sind
                    if cat1 is not None and cat1 != cat2:
                        obj2["Kategorien"] = cat1
        else:
            # Andernfalls hier optional eine Warnung oder Logik
            print(f"Warnung: Feld '{top_key}' ist keine Liste, sondern {type(entries).__name__}")

    # 5) Schreibe das aktualisierte zweite Dictionary in die Ausgabedatei
    try:
        with open(output_file, 'w', encoding='utf-8') as out:
            json.dump(data_second, out, ensure_ascii=False, indent=2)
        print(f"Zusammengeführte JSON wurde in '{output_file}' gespeichert.")
    except Exception as e:
        print(f"Fehler beim Schreiben in die Ausgabedatei '{output_file}': {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()