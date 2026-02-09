import pandas as pd
import re
from io import StringIO

# Supposons que vous avez extrait le texte du PDF (avec PyPDF2 ou pdfplumber)
pdf_text = """
1; RADOUANI; Mohamed; 10/08/1987; Masculin; Détergent; 2; 100 MAD
2; OUAFIQ; Samira; 11/10/1982; Masculin; Costume; 1; 4000 MAD
3; LHARROUCH; Oualid; 12/08/1990; Féminin; Véhicule; 1; 100000 MAD
4; LBOUKHARI; Aadnane; 03/08/1989; Masculin; Dentifrice; 4; 130 MAD
5; EZZERQUAL; Hanae; 07/07/1986; Masculin; Livre; 10; 140 MAD
6; AZZAOLI; Amira; 12/08/1990; Féminin; Véhicule; 1; 70000 MAD
7; MAGDALA; Mariam; 16/02/1987; Féminin; Tablette; 1; 770 MAD
8; BOUZID; Fouad; 25/04/1990; Masculin; Maison; 1; 1258000 MAD
9; EL BAJJAOUY; Karim; 18/03/1983; Masculin; Véhicule; 1; 59000 MAD
10; KHAYYA; Samir; 30/06/1989; Masculin; Véhicule; 1; 85000 MAD
11; EL AMRANI; Youssef; 20/01/1988; Masculin; Détergent; 2; 200 MAD
12; ELLAMAI; Hicham; 21/08/1987; Masculin; Véhicule; 1; 120000 MAD
13; BALI; Aicha; 22/08/1987; Masculin; Livre; 2; 220 MAD
"""

# Nettoyage du texte (suppression des lignes inutiles)
lines = [line.strip() for line in pdf_text.split('\n') if re.match(r'^\d+;', line)]

# Conversion en CSV
csv_data = StringIO('\n'.join(lines))
df = pd.read_csv(csv_data, sep=';', header=None, names=[
    "ID", "Nom", "Prénom", "Date de naissance", "Genre", "Produit", "Quantité", "Prix (MAD)"
])

# Correction des erreurs (ex: "Féminin" mal classé comme "Masculin")
df["Genre"] = df["Genre"].str.strip()  # Supprime les espaces

# Export vers CSV
df.to_csv("clients.csv", index=False, sep=';', encoding='utf-8-sig')
print("Fichier CSV généré : clients.csv")