#!/usr/bin/env python3
import json
import os
import sys
import glob

def main():
    if len(sys.argv) < 2:
        print("Usage: python merge_json_files.py <input_folder> [output_file]")
        sys.exit(1)

    input_folder = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) >= 3 else "merged.json"

    if not os.path.isdir(input_folder):
        print(f"Fehler: '{input_folder}' ist kein gültiger Ordner.")
        sys.exit(1)

    # Alle .json Dateien im Ordner ermitteln
    json_files = glob.glob(os.path.join(input_folder, "*.json"))
    if not json_files:
        print("Keine JSON-Dateien im angegebenen Ordner gefunden.")
        sys.exit(0)

    merged_data = []

    for json_file in json_files:
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            # Falls die JSON-Datei eine Liste enthält, erweitern wir die finale Liste.
            if isinstance(data, list):
                merged_data.extend(data)
            else:
                merged_data.append(data)
        except Exception as e:
            print(f"Fehler beim Lesen von {json_file}: {e}")

    try:
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(merged_data, f, ensure_ascii=False, indent=2)
        print(f"Zusammengeführte JSON-Datei wurde erstellt: {output_file}")
    except Exception as e:
        print(f"Fehler beim Schreiben der Datei {output_file}: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()