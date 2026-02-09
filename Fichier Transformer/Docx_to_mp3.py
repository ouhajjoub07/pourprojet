from docx import Document
from gtts import gTTS
import os

# Lire le fichier .docx
def lire_docx(fichier):
    doc = Document(fichier)
    texte_complet = []
    for para in doc.paragraphs:
        texte_complet.append(para.text)
    return "\n".join(texte_complet)

# Chemin vers votre fichier .docx
fichier_docx = "Entrer/Synonymes.docx"  # Remplacez par le chemin de votre fichier

# Extraire le texte
texte = lire_docx(fichier_docx)

# Convertir en audio
tts = gTTS(text=texte, lang='fr')

# Enregistrer le fichier audio
tts.save("Sortir/synonymes.mp3")