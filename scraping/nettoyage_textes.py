import pandas as pd
import re
import html
import spacy
from bs4 import BeautifulSoup

nlp = spacy.load("fr_core_news_sm")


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


def pretraiter_texte(texte):
    doc = nlp(texte)

    tokens = []

    for token in doc:
        if not token.is_stop and not token.is_punct and not token.is_space:
            tokens.append(token.lemma_)

    return " ".join(tokens)


# Charger le dataset brut (JSON avec les descriptions)
df = pd.read_json("projet_emploi/data/brutes/offres_details.json")

# Nettoyage de la colonne description
df["description_nettoyee"] = df["description"].apply(nettoyer_texte)

# Tokenisation + suppression stop words + lemmatisation
df["description_tokens"] = df["description_nettoyee"].apply(pretraiter_texte)

# Sauvegarde
df.to_csv("projet_emploi/data/nettoyees/offres_nettoyees.csv", index=False, encoding="utf-8-sig")

print("Nettoyage terminé.")
print("Fichier créé : data/nettoyees/offres_nettoyees.csv")