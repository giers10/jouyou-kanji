#!/usr/bin/env python3
import json
import sys

def main():
    if len(sys.argv) != 3:
        print("Usage: python check_chars_in_json.py text_file json_file")
        sys.exit(1)

    text_file = sys.argv[1]
    json_file = sys.argv[2]

    # Textdatei einlesen
    try:
        with open(text_file, 'r', encoding='utf-8') as f:
            text_data = f.read()
    except Exception as e:
        print(f"Fehler beim Lesen der Textdatei '{text_file}': {e}")
        sys.exit(1)

    # JSON-Datei laden (erwartet wird eine Liste von Dictionaries)
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            json_data = json.load(f)
    except Exception as e:
        print(f"Fehler beim Lesen der JSON-Datei '{json_file}': {e}")
        sys.exit(1)

    # Set mit allen "Kanji"-Einträgen anlegen
    kanji_set = set()
    for entry in json_data:
        # Falls das Dictionary das Feld "Kanji" besitzt, dem Set hinzufügen
        if "Kanji" in entry:
            kanji_set.add(entry["Kanji"])
        else:
            # Falls erwünscht, kann hier eine Warnung ausgegeben werden
            # print(f"Warnung: Ein Eintrag ohne 'Kanji'-Feld: {entry}")
            pass

    # Jeden einzelnen Character aus text_data prüfen
    for char in text_data:
        # Optional: Zeilenumbrüche, Tabs oder Leerzeichen überspringen
        # if char in ['\n', '\r', '\t', ' ']:
        #    continue

        # Prüfung, ob der Character in unserem Kanji-Set ist
        if char in kanji_set:
            print(f"'{char}' gefunden in JSON!")
        else:
            print(f"'{char}' NICHT in JSON gefunden!")

if __name__ == '__main__':
    main()