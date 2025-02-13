#!/usr/bin/env python3
import json
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python count_top_level.py input.json")
        sys.exit(1)

    input_file = sys.argv[1]

    # JSON-Datei laden
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Fehler beim Lesen der JSON-Datei '{input_file}': {e}")
        sys.exit(1)

    # Falls das geladene JSON ein Dictionary ist, durchlaufen wir dessen Schlüssel/Werte
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list):
                print(f"{key}: {len(value)} Einträge")
            else:
                print(f"{key}: Kein Listenfeld, keine Einträge zählbar")
    else:
        print("Das oberste Element ist keine Objektstruktur (kein Dictionary). "
              "Es können keine Top-Level Felder gezählt werden.")

if __name__ == '__main__':
    main()