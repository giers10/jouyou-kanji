import json
import sys

def reformat_entries(input_path, output_path):
    """
    Liest eine JSON-Datei ein und schreibt sie neu, sodass
    jeder Eintrag in Arrays (Listen) als kompakte Ein-Zeilen-JSON-Objekte
    ausgegeben wird.
    """
    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('{\n')
        items = list(data.items())
        for k_idx, (key, value) in enumerate(items):
            # Schreibe den Schlüssel der obersten Ebene
            f.write(f'  {json.dumps(key, ensure_ascii=False)}: [\n')
            # Einträge der Liste jeweils in einer Zeile
            for i, entry in enumerate(value):
                line = json.dumps(entry, ensure_ascii=False)
                comma = ',' if i < len(value) - 1 else ''
                f.write(f'    {line}{comma}\n')
            # Schließe die Liste
            closing_comma = ',' if k_idx < len(items) - 1 else ''
            f.write(f'  ]{closing_comma}\n')
        f.write('}\n')

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(f'Usage: python {sys.argv[0]} input.json output.json')
        sys.exit(1)
    reformat_entries(sys.argv[1], sys.argv[2])
