from gtts import gTTS
import os

text = "Bonjour je m'appelle abdellah ouhajjoub , j'ai 25 ans et je suis un developpeur web"

tts = gTTS(text=text, lang="fr")

tts.save("Sortir/sortie.mp3")