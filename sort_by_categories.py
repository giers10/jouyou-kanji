#!/usr/bin/env python3
import json
import sys

def sort_key(obj):
    """
    Liefert den Sortierschlüssel basierend auf der ersten Kategorie.
    Falls 'Kategorien' fehlt oder leer ist, verwenden wir einen leeren String.
    """
    cats = obj.get("Kategorien", [])
    if cats:
        return cats[0]  # Sortiert nach der ersten Kategorie
    return ""

def main():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Usage: python sort_by_categories.py <input.json> [output.json]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) == 3 else "sorted.json"

    # 1) JSON laden
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Fehler beim Laden der JSON-Datei '{input_file}': {e}")
        sys.exit(1)

    # Wir erwarten, dass 'data' ein Dictionary ist (z.B. {"1. Klasse": [...], "2. Klasse": [...]})
    if not isinstance(data, dict):
        print("Erwartet: Top-Level ist ein Dictionary mit Feldern, die Listen enthalten.")
        sys.exit(1)

    # 2) Jede Liste nach unserer sort_key-Funktion sortieren
    for field, items in data.items():
        if isinstance(items, list):
            items.sort(key=sort_key)

    # 3) Ausgabedatei manuell formatiert schreiben
    try:
        with open(output_file, "w", encoding="utf-8") as out:
            out.write("{\n")
            keys = list(data.keys())
            for i, key in enumerate(keys):
                out.write(f'  "{key}": [\n')

                items = data[key]
                if isinstance(items, list):
                    for j, item in enumerate(items):
                        # Ein einzelnes Objekt ohne Zeilenumbrüche dumpen
                        item_json = json.dumps(item, ensure_ascii=False, separators=(",", ":"))
                        out.write(f'    {item_json}')
                        if j < len(items) - 1:
                            out.write(",\n")  # Komma + Zeilenumbruch bis zum vorletzten
                        else:
                            out.write("\n")    # Nur Zeilenumbruch beim letzten
                else:
                    # Falls kein Array
                    out.write("    ")

                out.write("  ]")
                if i < len(keys) - 1:
                    out.write(",\n")
                else:
                    out.write("\n")
            out.write("}\n")

        print(f"Ergebnis geschrieben nach: {output_file}")
    except Exception as e:
        print(f"Fehler beim Schreiben von '{output_file}': {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()