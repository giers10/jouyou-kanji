#!/usr/bin/env python3
import json
import re
import sys

def remove_parentheses(text: str) -> str:
    """
    Entfernt aus text alle in Klammern stehenden Inhalte, 
    inklusive der Klammern und etwaigem davor stehenden Leerzeichen.
    """
    return re.sub(r"\s*\(.*?\)", "", text)

def main():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Usage: python remove_brackets.py <input.json> [output.json]")
        sys.exit(1)

    input_file = sys.argv[1]
    # Wenn kein 2. Argument angegeben ist, schreiben wir in "output.json"
    output_file = sys.argv[2] if len(sys.argv) == 3 else "output.json"

    # 1. JSON-Datei einlesen
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Fehler beim Einlesen der Datei {input_file}: {e}")
        sys.exit(1)

    # Wir gehen davon aus, dass data entweder eine Liste mit Objekten ist
    # oder ein Dictionary, das ggf. Listen enthält.
    # Für einfache Fälle einer Liste auf oberster Ebene reicht Folgendes:
    if isinstance(data, list):
        # Durchlaufe jeden Eintrag (Dictionary), der das Feld "Kategorien" hat
        for entry in data:
            if "Kategorien" in entry and isinstance(entry["Kategorien"], list):
                # Jede Kategorie in der Liste bereinigen
                entry["Kategorien"] = [
                    remove_parentheses(cat) for cat in entry["Kategorien"]
                ]
    elif isinstance(data, dict):
        # Falls die JSON-Struktur ein Dictionary auf oberster Ebene ist
        # und darin Listen von Einträgen hat:
        for key, value in data.items():
            if isinstance(value, list):
                for entry in value:
                    if "Kategorien" in entry and isinstance(entry["Kategorien"], list):
                        entry["Kategorien"] = [
                            remove_parentheses(cat) for cat in entry["Kategorien"]
                        ]
    else:
        print("Die JSON-Struktur ist weder Liste noch Dictionary. "
              "Skript muss ggf. angepasst werden.")
        sys.exit(1)

    # 3. Ergebnisdatei schreiben
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Bereinigte JSON wurde in {output_file} gespeichert.")
    except Exception as e:
        print(f"Fehler beim Schreiben der Datei {output_file}: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()