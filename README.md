# Jōyō-Kanji

Dieses Repository enthält alle 2136 Jōyō-Kanji (常用漢字) samt Übersetzungen und Kategorien, die man in Japan üblicherweise bis zum Abschluss der Sekundarstufe lernt. Die Daten liegen hier als JSON-Dateien vor. Zusätzlich finden sich die verwendeten Python-Skripte, um die Daten zu erstellen und zu kategorisieren.

---

## Inhalt

1. **`kanji.json`**  
   Enthält die 2136 Jōyō-Kanji mit folgenden Informationen (je nach Struktur können die Felder variieren):  
   - Japanisches Kanji  
   - Deutsche Bedeutung(en)  
   - Kun-Lesung (Hiragana) und On-Lesung (Katakana)  
   - Kategorien (z. B. Themengebiete, Schwierigkeitslevel, Schuljahr)

2. **`kategorien.txt`)**  
   - Enthält die gewählten Kategorien, um alle Kanji zu kategorisieren.

3. **Ordner, Python-Skripte (`*.py`), XML-Dateien und weitere .JSON-Dateien**  
   - Enthalten Listen und Funktionen, um die Kanji-Daten zu erstellen, zu bearbeiten oder zu kategorisieren.  
   - Können genutzt werden, um die JSON-Datei weiterzuverarbeiten (z. B. sortieren, filtern, konvertieren).

---

## Verwendung

1. **Repository klonen oder herunterladen**  
   ```bash
   git clone <URL-zu-diesem-Repository>
   ```

2. **JSON-Daten ansehen/bearbeiten**  
   - Öffne die `kanji.json` in einem Editor oder Programm, das JSON-Dateien verarbeiten kann.

3. **Python-Skripte ausführen**  
   - Stelle sicher, dass Python 3 installiert ist.  
   - Wechsle ins Verzeichnis des Repositories:  
     ```bash
     cd pfad/zum/Repository
     ```  
   - Führe ein Skript aus:  
     ```bash
     python name_des_skripts.py
     ```

4. **Anpassen der Daten**  
   - Du kannst die Skripte verändern, um unterschiedliche Ausgabedateien oder weitere Kategorien zu generieren.  
   - Die Skripte sollten ausreichend kommentiert sein, um den Einstieg zu erleichtern.

---

## Hintergrund

- **Jōyō-Kanji**  
  Die Jōyō-Kanji sind 2136 Kanji, die vom japanischen Bildungsministerium festgelegt wurden und den Kernwortschatz bilden, der in Schulen bis zum Abschluss der Sekundarstufe gelehrt wird. Wer diese Schriftzeichen beherrscht, kann in der Regel japanische Alltagstexte (Zeitungen, Bücher etc.) gut verstehen.

- **Kategorisierung**  
  Neben der traditionellen Einteilung nach Schuljahren (Klassen 1–6 Grundschule und Sekundarstufe) wird hier eine feinere Kategorisierung angeboten, die thematisch oder anhand des Schwierigkeitsgrads erfolgen kann. Ziel ist es, das Lernen zu erleichtern, indem verwandte Kanji oder ähnliche Schwierigkeitsstufen gruppiert werden.

---

## Lizenz

Die Daten und der Code in diesem Repository stehen unter der **CC0 1.0 Universal (Public Domain Dedication)**.  
Das bedeutet, dass sie ohne Einschränkungen kopiert, verändert, verbreitet oder sogar kommerziell genutzt werden dürfen – ohne weitere Bedingungen.

> **Kurzfassung**:  
> - Keine Einschränkungen bei der Nutzung  
> - Keine Urheberkennzeichnung erforderlich

Siehe [CC0 1.0 (deutsch)](https://creativecommons.org/publicdomain/zero/1.0/deed.de) für detaillierte Informationen.

---

## Kontakt & Hinweise

- **Fragen oder Feedback**?  
  Erstelle gerne ein Issue in diesem Repository oder kontaktiere mich über meine [Website](https://www.victorgiers.com/).

- **Verbesserungsvorschläge**?  
  Pull Requests sind willkommen!  

Viel Spaß beim Lernen und im Einsatz dieser Daten!