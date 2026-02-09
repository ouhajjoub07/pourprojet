import csv

def detect_delimiter(file_path, encoding='latin-1'):
    """Détecte automatiquement le délimiteur du fichier CSV"""
    delimiters = [',', ';', '\t']
    with open(file_path, 'r', encoding=encoding) as f:
        first_line = f.readline()
    return max(delimiters, key=lambda d: first_line.count(d))

def detect_encoding(file_path):
    """Détecte l'encodage du fichier"""
    encodings = ['utf-8', 'latin-1', 'iso-8859-1', 'windows-1252']
    for encoding in encodings:
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                f.read()
            return encoding
        except UnicodeDecodeError:
            continue
    return 'latin-1'

def csv_to_txt(input_csv, output_txt, output_delimiter=','):
    """
    Convertit un fichier CSV en TXT avec le séparateur spécifié.
    
    Args:
        input_csv: Chemin du fichier CSV d'entrée
        output_txt: Chemin du fichier TXT de sortie
        output_delimiter: Séparateur de sortie (',', ';' ou '\t')
    """
    try:
        # Détection de l'encodage et du délimiteur
        encoding = detect_encoding(input_csv)
        input_delimiter = detect_delimiter(input_csv, encoding)
        
        print(f"Encodage détecté: {encoding}")
        print(f"Délimiteur détecté: {repr(input_delimiter)}")

        with open(input_csv, 'r', encoding=encoding) as csv_file:
            # Lire le fichier avec le bon délimiteur
            reader = csv.reader(csv_file, delimiter=input_delimiter)
            rows = list(reader)
            
            # Écrire le fichier de sortie
            with open(output_txt, 'w', encoding='utf-8') as txt_file:
                for row in rows:
                    line = output_delimiter.join(row)
                    txt_file.write(line + '\n')
        
        print(f"Conversion réussie! Fichier '{output_txt}' créé avec le séparateur '{output_delimiter}'.")
    
    except Exception as e:
        print(f"Erreur: {str(e)}")

if __name__ == "__main__":
    print("Convertisseur CSV vers TXT")
    input_file = input("Chemin du fichier CSV: ").strip(' "\'')
    output_file = input("Chemin du fichier TXT: ").strip(' "\'')
    
    print("\nOptions de séparateur de sortie:")
    print("1. Virgule (,)")
    print("2. Point-virgule (;)")
    print("3. Tabulation (\\t)")
    
    choice = input("Votre choix (1-3): ").strip()
    output_delimiter = ',' if choice == '1' else ';' if choice == '2' else '\t'
    
    csv_to_txt(input_file, output_file, output_delimiter)