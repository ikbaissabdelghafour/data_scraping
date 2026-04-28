# Module d'analyse exploratoire des offres d'emploi
# Ce script effectue une analyse statistique et visuelle des données scrapées
import json
import re
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter

INPUT_JSON = "projet_emploi/data/brutes/offres_details.json"
OUTPUT_DIR = "projet_emploi/data/analysees"
RAPPORT_DIR = "projet_emploi/rapports"

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(RAPPORT_DIR, exist_ok=True)

# Liste des compétences techniques à rechercher dans les descriptions
competences_keywords = [
    "python", "java", "javascript", "php", "html", "css",
    "sql", "mysql", "postgresql", "mongodb",
    "react", "angular", "vue", "laravel", "django", "flask",
    "spring", "node.js", "express",
    "git", "github", "docker", "linux",
    "machine learning", "deep learning", "data analysis",
    "power bi", "excel", "tensorflow", "pytorch",
    "nlp", "api", "rest", "scrum", "agile"
]


# Nettoie le texte en mettant en minuscule et en normalisant les espaces
def clean_text(text):
    if not text:
        return ""
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text


# Extrait les compétences présentes dans une description d'offre
def extract_skills(description):
    description = clean_text(description)
    found_skills = []

    for skill in competences_keywords:
        if skill.lower() in description:
            found_skills.append(skill)

    return found_skills


# Charge les données JSON des offres scrapées
def load_data():
    with open(INPUT_JSON, "r", encoding="utf-8") as file:
        data = json.load(file)

    df = pd.DataFrame(data)
    return df


# Génère un nuage de mots à partir des descriptions des offres
def generate_wordcloud(df):
    all_text = " ".join(df["description"].dropna().astype(str))

    wordcloud = WordCloud(
        width=1000,
        height=500,
        background_color="white"
    ).generate(all_text)

    plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Nuage de mots des offres d'emploi")
    plt.savefig(f"{RAPPORT_DIR}/wordcloud.png")
    plt.show()


# Analyse statistique des offres : répartition géographique, compétences, salaires
def analyse_statistics(df):
    total_offres = len(df)

    repartition_ville = df["region"].value_counts()

    all_skills = []
    for skills in df["competences_extraites"]:
        all_skills.extend(skills)

    top_skills = Counter(all_skills).most_common(10)

    salaire_disponible = df["salaire"].dropna()

    rapport = {
        "nombre_total_offres": total_offres,
        "repartition_geographique": repartition_ville.to_dict(),
        "top_10_competences": dict(top_skills),
        "nombre_offres_avec_salaire": len(salaire_disponible)
    }

    return rapport, repartition_ville, top_skills


# Crée les visualisations graphiques (bar charts)
def create_visualisations(repartition_ville, top_skills):
    plt.figure(figsize=(10, 5))
    repartition_ville.head(10).plot(kind="bar")
    plt.title("Répartition géographique des offres")
    plt.xlabel("Ville / Région")
    plt.ylabel("Nombre d'offres")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{RAPPORT_DIR}/repartition_geographique.png")
    plt.show()

    skills = [skill[0] for skill in top_skills]
    counts = [skill[1] for skill in top_skills]

    plt.figure(figsize=(10, 5))
    sns.barplot(x=counts, y=skills)
    plt.title("Top 10 des compétences demandées")
    plt.xlabel("Nombre d'apparitions")
    plt.ylabel("Compétences")
    plt.tight_layout()
    plt.savefig(f"{RAPPORT_DIR}/top_competences.png")
    plt.show()


# Sauvegarde les résultats analysés en CSV et JSON
def save_results(df, rapport):
    df.to_csv(f"{OUTPUT_DIR}/offres_enrichies.csv", index=False, encoding="utf-8-sig")

    with open(f"{RAPPORT_DIR}/rapport_statistiques.json", "w", encoding="utf-8") as file:
        json.dump(rapport, file, ensure_ascii=False, indent=4)

    print("Analyse sauvegardée avec succès.")


# Point d'entrée principal du script d'analyse
if __name__ == "__main__":
    df = load_data()

    df["description"] = df["description"].fillna("")
    df["competences_extraites"] = df["description"].apply(extract_skills)

    generate_wordcloud(df)

    rapport, repartition_ville, top_skills = analyse_statistics(df)

    create_visualisations(repartition_ville, top_skills)

    save_results(df, rapport)

    print("Nombre total d'offres:", rapport["nombre_total_offres"])
    print("Top 10 compétences:", rapport["top_10_competences"])