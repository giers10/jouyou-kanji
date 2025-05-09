#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import sys
from collections import defaultdict
from bs4 import BeautifulSoup

def parse_new_table(xml_path):
    """
    Liest die HTML-Tabelle aus xml_path ein und gibt ein dict zurück,
    dessen Schlüssel die Schuljahresstufen (Grade) sind, und Werte Listen
    von Kanji-Einträgen mit allen Spaltenwerten.
    """
    # Datei einlesen
    with open(xml_path, encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    table = soup.find('table')
    if not table:
        raise RuntimeError("Keine <table> im Dokument gefunden.")

    # Datenstruktur für Gruppierung
    by_grade = defaultdict(list)

    # Wir überspringen das header <tr>
    for tr in table.find_all('tr')[1:]:
        tds = tr.find_all('td')
        if len(tds) < 9:
            # unvollständige Zeile überspringen
            continue

        # Spalten extrahieren
        kanji      = tds[1].get_text(strip=True)
        old_form   = tds[2].get_text(strip=True)
        radical    = tds[3].get_text(strip=True)
        strokes    = tds[4].get_text(strip=True)
        grade      = tds[5].get_text(strip=True)
        year_added = tds[6].get_text(strip=True)
        meaning    = tds[7].get_text(strip=True)

        # Readings: split durch <br>, dann durch Komma
        raw = tds[8]
        parts = raw.decode_contents().split('<br')
        readings = []
        for part in parts:
            text = BeautifulSoup(part, 'lxml').get_text()
            for r in text.replace('\u3000', ' ').split(','):
                r = r.strip()
                if r:
                    readings.append(r)

        entry = {
            "Kanji": kanji,
            "Old": old_form,
            "Radical": radical,
            "Strokes": int(strokes) if strokes.isdigit() else strokes,
            "YearAdded": year_added,
            "EnglishMeaning": meaning,
            "Readings": readings
        }

        by_grade[grade].append(entry)

    return by_grade

def write_json(data, out_path):
    """
    Schreibt das dict `data` als JSON-Datei mit Unicode-Ausgabe und Einrückung.
    """
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Erfolgreich geschrieben: {out_path}")

if __name__ == "__main__":
    xml_file  = sys.argv[1] if len(sys.argv) > 1 else "new_table.xml"
    json_file = sys.argv[2] if len(sys.argv) > 2 else "updated_kanji.json"

    grouped = parse_new_table(xml_file)
    write_json(grouped, json_file)