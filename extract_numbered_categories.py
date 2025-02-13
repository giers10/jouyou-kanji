#!/usr/bin/env python3
import json
import sys
import re

def find_objects_with_numbered_categories(data, pattern, results):
    """
    Durchsucht rekursiv jede Struktur (Liste/Dictionary) nach Objekten,
    die "Kategorien" als Liste haben und mindestens einen Eintrag
    besitzen, der dem Regex 'pattern' entspricht.
    """
    if isinstance(data, list):
        # Falls 'data' eine Liste ist, prüfe jedes Element darin
        for item in data:
            find_objects_with_numbered_categories(item, pattern, results)

    elif isinstance(data, dict):
        # Wenn 'data' ein Dictionary ist, zuerst ggf. Kategorien prüfen
        cat_list = data.get("Kategorien")
        if isinstance(cat_list, list):
            for cat in cat_list:
                if pattern.match(cat):
                    # Falls eine Kategorie passt, nimm dieses Dictionary ins Ergebnis
                    results.append(data)
                    break  # Reicht ein einziger Treffer

        # Dann weiter in allen Werten des Dicts suchen
        for value in data.values():
            find_objects_with_numbered_categories(value, pattern, results)

    else:
        # Strings, Zahlen etc. ignorieren wir
        pass

def main():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Usage: python extract_numbered_categories.py <input.json> [output.json]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) == 3 else "extracted.json"

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Fehler beim Lesen der Datei '{input_file}': {e}")
        sys.exit(1)

    # Muster: Zahl + Punkt + Leerzeichen am Zeilenanfang
    pattern = re.compile(r'^\d+\.\s')

    # Hier sammeln wir alle passenden Objekte
    results = []

    # Starte die Rekursion am Wurzelobjekt (data)
    find_objects_with_numbered_categories(data, pattern, results)

    # Speichere die gefundenen Datensätze in eine neue JSON-Datei
    try:
        with open(output_file, "w", encoding="utf-8") as out:
            json.dump(results, out, ensure_ascii=False, indent=2)
        print(f"Extrahierte Einträge wurden in '{output_file}' gespeichert.")
    except Exception as e:
        print(f"Fehler beim Schreiben in '{output_file}': {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()