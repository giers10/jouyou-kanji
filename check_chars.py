#!/usr/bin/env python3
import sys

def main():
    # Es werden zwei Dateinamen als Kommandozeilenargumente erwartet:
    #   1. Die Datei mit den Zeichen, die geprüft werden sollen.
    #   2. Die Datei, in der die Vorkommen überprüft werden.
    if len(sys.argv) != 3:
        print("Usage: python check_chars.py alle_joyou-kani.txt merged.json")
        sys.exit(1)

    zeichen_datei = sys.argv[1]
    text_datei = sys.argv[2]

    # Lese den Inhalt der Datei mit den Zeichen
    try:
        with open(zeichen_datei, 'r', encoding='utf-8') as f:
            # Hier gehen wir davon aus, dass alle relevanten Zeichen in der Datei stehen.
            # Mit set() stellen wir sicher, dass jedes Zeichen nur einmal geprüft wird.
            zeichen_inhalt = f.read()
            zu_pruefende_zeichen = set(zeichen_inhalt)
    except Exception as e:
        print(f"Fehler beim Öffnen von {zeichen_datei}: {e}")
        sys.exit(1)

    # Lese den Inhalt der zweiten Datei, in der gesucht werden soll
    try:
        with open(text_datei, 'r', encoding='utf-8') as f:
            text_inhalt = f.read()
    except Exception as e:
        print(f"Fehler beim Öffnen von {text_datei}: {e}")
        sys.exit(1)

    # Für jedes Zeichen aus der ersten Datei überprüfen, wie oft es in der zweiten Datei vorkommt
    for zeichen in zu_pruefende_zeichen:
        anzahl = text_inhalt.count(zeichen)
        if anzahl != 1:
            print(f"Warnung: Das Zeichen '{zeichen}' kommt {anzahl} mal vor!")

if __name__ == '__main__':
    main()