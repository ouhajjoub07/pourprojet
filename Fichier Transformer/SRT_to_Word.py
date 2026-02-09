from docx import Document
import re

def nettoyer_docx(chemin_entree, chemin_sortie):
    doc = Document(chemin_entree)
    doc_nettoye = Document()

    contenu_concatene = ""  # ← toutes les phrases seront ajoutées ici

    # Expressions régulières améliorées
    pattern_temps = re.compile(r'\d+:\d+:\d+(?:,\d+)?\s*-->\s*\d+:\d+:\d+(?:,\d+)?')
    pattern_nombre_seul = re.compile(r'^\d+$')

    for paragraphe in doc.paragraphs:
        ligne = paragraphe.text.strip()

        if not ligne:
            continue

        if pattern_nombre_seul.match(ligne):
            continue
        if pattern_temps.match(ligne):
            continue

        contenu_concatene += ligne + " "  # ← ajoute la phrase suivie d'un espace

    # Ajouter tout dans un seul paragraphe
    doc_nettoye.add_paragraph(contenu_concatene.strip())

    # Sauvegarder le fichier Word
    doc_nettoye.save(chemin_sortie)
    print(f"✅ Texte fusionné enregistré dans : {chemin_sortie}")

# Exemple d'utilisation
chemin_fichier_docx = "Entrer/article-1.docx"
chemin_fichier_sortie = "Sortie/article-1.docx"

nettoyer_docx(chemin_fichier_docx, chemin_fichier_sortie)
