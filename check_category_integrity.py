#!/usr/bin/env python3
import json
import sys

# Ein rekursiver Helfer, der durch die gesamte Datenstruktur wandert.
def check_categories_in_structure(data, valid_categories, path="root"):
    """
    Prüft rekursiv alle Dictionaries/Listen in 'data'.
    Falls ein Dictionary den Key 'Kategorien' enthält,
    wird jede Kategorie gegen valid_categories abgeglichen.
    """
    # Wenn data ein Dictionary ist, durchlaufe alle Keys/Values.
    if isinstance(data, dict):
        # 1) Falls "Kategorien" vorhanden ist, diese prüfen
        if "Kategorien" in data:
            # Hole – falls vorhanden – den Wert aus "Kanji", um bei Warnungen mehr Kontext zu haben
            kanji_symbol = data.get("Kanji", "Unbekannt")
            for cat in data["Kategorien"]:
                if cat not in valid_categories:
                    print(f"Warnung: Unbekannte Kategorie '{cat}' "
                          f"bei Kanji '{kanji_symbol}' (Pfad: {path})")

        # 2) Rekursiv über alle Werte des Dictionaries gehen
        for key, value in data.items():
            # Neuer Pfad für die Tiefe
            new_path = f"{path}.{key}"
            check_categories_in_structure(value, valid_categories, new_path)

    # Wenn data eine Liste ist, rufe check_categories_in_structure auf jedes Element auf
    elif isinstance(data, list):
        for index, item in enumerate(data):
            new_path = f"{path}[{index}]"
            check_categories_in_structure(item, valid_categories, new_path)

    # Andere Datentypen (z. B. Strings, Zahlen etc.) ignorieren wir einfach
    else:
        pass


def main():
    if len(sys.argv) != 2:
        print("Usage: python check_categories_nested.py <input.json>")
        sys.exit(1)

    json_file = sys.argv[1]

    # Definiere hier dein Set an gültigen Kategorien (ohne die Klammer-Beispiele).
    valid_categories = {
        # 1.1 Körper und Gesundheit
        "1.1 Körper und Gesundheit",
        "1.1.1 Körperteile",
        "1.1.2 Organe",
        "1.1.3 Krankheiten und Verletzungen",

        # 1.2 Natur
        "1.2 Natur",
        "1.2.1 Elemente",
        "1.2.2 Geographie",
        "1.2.3 Pflanzenwelt",
        "1.2.4 Tierwelt",
        "1.2.5 Himmelskörper",
        "1.2.6 Wetter",

        # 1.3 Zivilisation und Gesellschaft
        "1.3 Zivilisation und Gesellschaft",
        "1.3.1 Familie und Beziehungen",
        "1.3.2 Berufe",
        "1.3.3 Gemeinschaften",
        "1.3.4 Gebäude und Orte",
        "1.3.5 Politik und Regierung",

        # 1.4 Technologie und Wissenschaft
        "1.4 Technologie und Wissenschaft",
        "1.4.1 Maschinen",
        "1.4.2 Werkzeuge",
        "1.4.3 Elektronik",
        "1.4.4 Wissenschaftliche Begriffe",
        "1.4.5 Zahlen",

        # 1.5 Verbrauchs- und Konsumgüter
        "1.5 Verbrauchs- und Konsumgüter",
        "1.5.1 Lebensmittel",
        "1.5.2 Getränke",
        "1.5.3 Kleidung",
        "1.5.4 Haushaltsgegenstände",
        "1.5.5 Unterhaltung",

        # 1.6 Transport und Verkehr
        "1.6 Transport und Verkehr",
        "1.6.1 Verkehrsmittel",
        "1.6.2 Infrastruktur",

        # 1.7 Zeit und Raum
        "1.7 Zeit und Raum",
        "1.7.1 Zeitbegriffe",
        "1.7.2 Raumbegriffe",

        # 1.8.1 Gefühle
        "1.8.1 Gefühle",
        "1.8.2 Ideen und Konzepte",
        "1.8.3 Zustände",

        # 1.9 Religion und Spiritualität
        "1.9 Religion und Spiritualität",
        "1.9.1 Gottheiten",
        "1.9.2 Rituale",
        "1.9.3 Heilige Schriften und Orte",
        "1.9.4 Symbole",

        # 1.10 Kunst und Kultur
        "1.10 Kunst und Kultur",
        "1.10.1 Kunstformen",
        "1.10.2 Künstlerische Werkzeuge",
        "1.10.3 Werke",
        "1.10.4 Konzepte",

        # 1.11 Wirtschaft und Finanzen
        "1.11 Wirtschaft und Finanzen",
        "1.11.1 Geld und Währungen",
        "1.11.2 Institutionen",
        "1.11.3 Begriffe",

        # 1.12 Bildung und Wissen
        "1.12 Bildung und Wissen",
        "1.12.1 Schulen und Universitäten",
        "1.12.2 Lernmaterialien",
        "1.12.3 Disziplinen",

        # 1.13 Spiele und Freizeit
        "1.13 Spiele und Freizeit",
        "1.13.1 Spiele",
        "1.13.2 Sportarten",
        "1.13.3 Freizeitaktivitäten",

        # 1.14 Essen und Trinken
        "1.14 Essen und Trinken",
        "1.14.1 Speisen",
        "1.14.2 Getränke",
        "1.14.3 Küchenwerkzeuge",

        # 1.15 Emotionen und Persönlichkeit
        "1.15 Emotionen und Persönlichkeit",
        "1.15.1 Positive Emotionen",
        "1.15.2 Negative Emotionen",
        "1.15.3 Charaktereigenschaften",

        # 2 VERBEN
        "2 VERBEN",

        # 2.1 Physische Aktivitäten
        "2.1 Physische Aktivitäten",
        "2.1.1 Bewegung",
        "2.1.2 Arbeit",
        "2.1.3 Haushalt",

        # 2.2 Sinneswahrnehmung
        "2.2 Sinneswahrnehmung",
        "2.2.1 Sehen",
        "2.2.2 Hören",
        "2.2.3 Fühlen",
        "2.2.4 Riechen",
        "2.2.5 Schmecken",

        # 2.3 Kommunikation
        "2.3 Kommunikation",
        "2.3.1 Sprechen",
        "2.3.2 Schreiben",
        "2.3.3 Zuhören und Antworten",

        # 2.4 Emotionen und mentale Aktivitäten
        "2.4 Emotionen und mentale Aktivitäten",
        "2.4.1 Gefühle ausdrücken",
        "2.4.2 Denken",
        "2.4.3 Erinnern und Vergessen",

        # 2.5 Handeln und Reagieren
        "2.5 Handeln und Reagieren",
        "2.5.1 Entscheidungen",
        "2.5.2 Helfen und Unterstützen",
        "2.5.3 Angreifen und Verteidigen",

        # 2.6 Natur und Umwelt
        "2.6 Natur und Umwelt",
        "2.6.1 Wetterverben",
        "2.6.2 Lebensprozesse",

        # 2.7 Soziale Interaktionen
        "2.7 Soziale Interaktionen",
        "2.7.1 Zusammenarbeit",
        "2.7.2 Konflikte",

        # 2.8 Naturprozesse
        "2.8 Naturprozesse",
        "2.8.1 Wachstum",
        "2.8.2 Zerstörung",
        "2.8.3 Naturkräfte",

        # 2.9 Wirtschaftliches Handeln
        "2.9 Wirtschaftliches Handeln",
        "2.9.1 Kaufen und Verkaufen",
        "2.9.2 Produzieren",
        "2.9.3 Konsumieren",

        # 2.10 Reisen und Transport
        "2.10 Reisen und Transport",
        "2.10.1 Bewegung",
        "2.10.2 Navigation",
        "2.10.3 Logistik",

        # 2.11 Kreative Aktivitäten
        "2.11 Kreative Aktivitäten",
        "2.11.1 Malen und Zeichnen",
        "2.11.2 Schreiben",
        "2.11.3 Musizieren",

        # 2.12 Technologische Tätigkeiten
        "2.12 Technologische Tätigkeiten",
        "2.12.1 Nutzung",
        "2.12.2 Reparatur",
        "2.12.3 Entwicklung",

        # 2.13 Gefühle ausdrücken
        "2.13 Gefühle ausdrücken",
        "2.13.1 Lachen und Weinen",
        "2.13.2 Aggression",
        "2.13.3 Empathie",

        # 2.14 Soziale Aktivitäten
        "2.14 Soziale Aktivitäten",
        "2.14.1 Gruppeninteraktion",
        "2.14.2 Zwischenmenschlich",
        "2.14.3 Führung",

        # 2.15 Spiel und Sport
        "2.15 Spiel und Sport",
        "2.15.1 Spielen",
        "2.15.2 Sport treiben",

        # 3 ADJEKTIVE
        "3 ADJEKTIVE",

        # 3.1 Eigenschaften von Dingen
        "3.1 Eigenschaften von Dingen",
        "3.1.1 Farben",
        "3.1.2 Formen",
        "3.1.3 Größen",
        "3.1.4 Materialien",

        # 3.2 Qualitäten und Bewertungen
        "3.2 Qualitäten und Bewertungen",
        "3.2.1 Subjektive Bewertungen",
        "3.2.2 Objektive Bewertungen",

        # 3.3 Emotionale Zustände
        "3.3 Emotionale Zustände",
        "3.3.1 Positive Gefühle",
        "3.3.2 Negative Gefühle",

        # 3.4 Physische Zustände
        "3.4 Physische Zustände",
        "3.4.1 Temperatur",
        "3.4.2 Texturen",
        "3.4.3 Gewicht",

        # 3.5 Zeitliche Eigenschaften
        "3.5 Zeitliche Eigenschaften",
        "3.5.1 Häufigkeit",
        "3.5.2 Dauer",

        # 3.6 Zustände und Prozesse
        "3.6 Zustände und Prozesse",
        "3.6.1 Aktivität",
        "3.6.2 Veränderungen",

        # 3.7 Räumliche Eigenschaften
        "3.7 Räumliche Eigenschaften",
        "3.7.1 Position",
        "3.7.2 Entfernung",

        # 3.8 Charaktereigenschaften
        "3.8 Charaktereigenschaften",
        "3.8.1 Positive",
        "3.8.2 Negative",

        # 3.9 Soziale Beschreibungen
        "3.9 Soziale Beschreibungen",
        "3.9.1 Gesellschaftlich",
        "3.9.2 Beziehungen",

        # 3.10 Geschmack und Geruch
        "3.10 Geschmack und Geruch",
        "3.10.1 Geschmack",
        "3.10.2 Geruch",

        # 3.11 Töne und Akustik
        "3.11 Töne und Akustik",
        "3.11.1 Lautstärke",
        "3.11.2 Klangqualität",

        # 3.12 Bewegung und Geschwindigkeit
        "3.12 Bewegung und Geschwindigkeit",
        "3.12.1 Bewegungsarten",
        "3.12.2 Geschwindigkeit",

        # 3.13 Moralische Bewertungen
        "3.13 Moralische Bewertungen",
        "3.13.1 Ethik",
        "3.13.2 Tugenden und Laster",

        # 3.14 Komplexität und Struktur
        "3.14 Komplexität und Struktur",
        "3.14.1 Einfachheit",
        "3.14.2 Ordnung",

        # 3.15 Zustand und Erscheinung
        "3.15 Zustand und Erscheinung",
        "3.15.1 Neuheit",
        "3.15.2 Qualität",

        # 3.16 Beziehungen zur Zeit
        "3.16 Beziehungen zur Zeit",
        "3.16.1 Vergangenheit",
        "3.16.2 Zukunft",

        # 3.17 Vielfalt und Einzigartigkeit
        "3.17 Vielfalt und Einzigartigkeit",
        "3.17.1 Vielfalt",
        "3.17.2 Einzigartigkeit"
    }

    # JSON-Datei laden
    try:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Fehler beim Einlesen der JSON-Datei '{json_file}': {e}")
        sys.exit(1)

    # Starte die rekursive Prüfung (beginnt beim 'root'-Pfad)
    check_categories_in_structure(data, valid_categories, path="root")


if __name__ == "__main__":
    main()