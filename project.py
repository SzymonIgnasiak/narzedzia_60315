import sys
import os
import json
import yaml
from lxml import etree

def load_file(filepath):
    if not os.path.exists(filepath):
        print(f"Błąd: Plik wejściowy '{filepath}' nie istnieje.")
        sys.exit(1)
        
    ext = os.path.splitext(filepath)[1].lower()
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if ext == '.json':
            return json.loads(content)
        elif ext in ['.yml', '.yaml']:
            return yaml.safe_load(content)
        elif ext == '.xml':
            root = etree.fromstring(content.encode('utf-8'))
            return xml_to_dict(root)
        else:
            print(f"Błąd: Nieobsługiwany format pliku '{ext}'.")
            sys.exit(1)
    except Exception as e:
        print(f"Błąd składni w pliku {filepath}: {e}")
        sys.exit(1)

def save_file(data, filepath):
    ext = os.path.splitext(filepath)[1].lower()
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            if ext == '.json':
                json.dump(data, f, indent=4, ensure_ascii=False)
            elif ext in ['.yml', '.yaml']:
                yaml.dump(data, f, allow_unicode=True, default_flow_style=False)
            elif ext == '.xml':
                root = dict_to_xml('root', data)
                tree_str = etree.tostring(root, pretty_print=True, encoding='utf-8').decode('utf-8')
                f.write(tree_str)
            else:
                print(f"Błąd: Nieobsługiwany format pliku '{ext}'.")
                sys.exit(1)
        print(f"Przekonwertowano i zapisano do {filepath}")
    except Exception as e:
        print(f"Błąd podczas zapisu do pliku {filepath}: {e}")
        sys.exit(1)

def xml_to_dict(element):
    if len(element) == 0:
        return element.text
    return {child.tag: xml_to_dict(child) for child in element}

def dict_to_xml(tag, d):
    elem = etree.Element(tag)
    if isinstance(d, dict):
        for key, val in d.items():
            child = dict_to_xml(key, val)
            elem.append(child)
    else:
        elem.text = str(d)
    return elem

def main():
    if len(sys.argv) != 3:
        print("Sposób użycia: program.exe pathFile1.x pathFile2.y")
        print("Gdzie x i y to: .xml, .json, .yml, .yaml")
        sys.exit(1)
        
    file1 = sys.argv[1]
    file2 = sys.argv[2]
    
    data = load_file(file1)
    save_file(data, file2)

if __name__ == "__main__":
    main()