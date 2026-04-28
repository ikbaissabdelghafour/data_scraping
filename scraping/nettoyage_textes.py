# Module de nettoyage et prétraitement des textes des offres d'emploi
# Utilise spaCy pour la tokenisation et la lemmatisation en français
import pandas as pd
import re
import html
import spacy
from bs4 import BeautifulSoup

# Chargement du modèle spaCy français pour le traitement NLP
nlp = spacy.load("fr_core_news_sm")


# Nettoie un texte en supprimant HTML, caractères spéciaux et normalisant les espaces
def nettoyer_texte(texte):
    if pd.isna(texte):
        return ""

    texte = str(texte)

    # Corriger les problèmes d'encodage HTML
    texte = html.unescape(texte)

    # Supprimer les balises HTML
    texte = BeautifulSoup(texte, "html.parser").get_text(" ")

    # Supprimer les caractères spéciaux non désirés
    texte = re.sub(r"[^a-zA-ZÀ-ÿ0-9\s.,;:!?()\-']", " ", texte)
    # Normaliser les espaces
    texte = re.sub(r"\s+", " ", texte)

    return texte.strip().lower()


# Prétraite le texte : tokenisation, suppression des stop words et lemmatisation
def pretraiter_texte(texte):
    doc = nlp(texte)

    tokens = []

    for token in doc:
        if not token.is_stop and not token.is_punct and not token.is_space:
            tokens.append(token.lemma_)

    return " ".join(tokens)


# Chargement du fichier JSON contenant les descriptions brutes des offres
df = pd.read_json("data/brutes/offres_details.json")

# Application du nettoyage sur la colonne description
df["description_nettoyee"] = df["description"].apply(nettoyer_texte)

# Prétraitement NLP : tokenisation, suppression des stop words et lemmatisation
df["description_tokens"] = df["description_nettoyee"].apply(pretraiter_texte)

# Sauvegarde du dataset nettoyé au format CSV
df.to_csv("data/nettoyees/offres_nettoyees.csv", index=False, encoding="utf-8-sig")

print("Nettoyage terminé.")
print("Fichier créé : data/nettoyees/offres_nettoyees.csv")