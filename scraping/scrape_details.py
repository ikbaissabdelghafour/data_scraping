# Module de scraping des détails des offres d'emploi
# Extrait les informations détaillées depuis les pages individuelles des offres
import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import time
import random
import re
from tqdm import tqdm
# En-têtes HTTP pour simuler un navigateur et éviter le blocage
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; StudentProject/1.0)"
}
 
# Chemin du fichier CSV contenant les URLs des offres à scraper
INPUT_CSV = "data/brutes/urls_offres.csv"
# Chemin de sortie pour le fichier JSON avec les détails extraits
OUTPUT_JSON = "data/brutes/offres_details.json"
 
 
# Nettoie un texte en supprimant les espaces superflus
def clean_text(text):
    if text is None:
        return None
 
    text = text.strip()
    text = re.sub(r"\s+", " ", text)
    return text
 
 
# Récupère le HTML d'une page avec mécanisme de retry en cas d'échec
def get_page_with_retry(url, retries=3, timeout=10):
    for attempt in range(retries):
        try:
            response = requests.get(url, headers=HEADERS, timeout=timeout)
 
            if response.status_code == 200:
                return response.text
 
            elif response.status_code == 404:
                print("Page non trouvée:", url)
                return None
 
            else:
                print("Erreur HTTP:", response.status_code)
 
        except requests.exceptions.Timeout:
            print("Timeout:", url)
 
        except requests.exceptions.RequestException as e:
            print("Erreur requête:", e)
 
        time.sleep(random.uniform(2, 5))
 
    return None
 
 
# Extrait les détails d'une offre d'emploi depuis son URL
def extract_offer_details(url):
    html = get_page_with_retry(url)
 
    if html is None:
        return {
            "url": url,
            "status": "failed"
        }
 
    soup = BeautifulSoup(html, "html.parser")
 
    try:
        title = soup.find("h1")
        titre = clean_text(title.get_text()) if title else None
 
        full_text = clean_text(soup.get_text(" "))
 
        entreprise = None
        description = None
        competences = None
        salaire = None
        contrat = None
        experience = None
        niveau_etudes = None
        region = None
 
        # Extraction simple depuis le texte complet
        if "Entreprise" in full_text:
            entreprise = "À extraire selon la structure HTML réelle"
 
        if "Description" in full_text:
            description = full_text
 
        # Recherche salaire avec regex
        salary_pattern = r"(\d{3,6})\s*(MAD|DH|DHS|dirhams|MAD/mois)?"
        salary_match = re.search(salary_pattern, full_text, re.IGNORECASE)
 
        if salary_match:
            salaire = salary_match.group(0)
 
        # Extraction de champs fréquents sur Emploi.ma
        labels = {
            "Contrat proposé": "contrat",
            "Niveau d'expérience": "experience",
            "Niveau d´études requis": "niveau_etudes",
            "Région de": "region",
            "Compétences clés": "competences"
        }
 
        for label, field in labels.items():
            pattern = label + r"\s*:\s*([^|]+)"
            match = re.search(pattern, full_text)
 
            if match:
                value = clean_text(match.group(1))
 
                if field == "contrat":
                    contrat = value
                elif field == "experience":
                    experience = value
                elif field == "niveau_etudes":
                    niveau_etudes = value
                elif field == "region":
                    region = value
                elif field == "competences":
                    competences = value
 
        return {
            "url": url,
            "titre": titre,
            "entreprise": entreprise,
            "region": region,
            "contrat": contrat,
            "experience": experience,
            "niveau_etudes": niveau_etudes,
            "description": description,
            "competences": competences,
            "salaire": salaire,
            "status": "success" 
        }
 
    except Exception as e:
        return {
            "url": url,
            "status": "error",
            "error": str(e)
        }
 
 
# Scrape les détails de toutes les offres listées dans le fichier CSV
def scrape_all_details(limit=None):
    df = pd.read_csv(INPUT_CSV)
    urls = df["url_offre"].dropna().unique()
 
    # Limiter à N URLs pour test
    if limit:
        urls = urls[:limit]
        print(f"Mode TEST: {limit} URLs uniquement")
 
    offres = []
 
    for url in tqdm(urls, desc="Scraping des offres"):
        offre = extract_offer_details(url)
        offres.append(offre)
 
        delay = random.uniform(2, 5)
        time.sleep(delay)
 
    return offres
 
 
# Sauvegarde les données scrapées dans un fichier JSON
def save_to_json(data):
    with open(OUTPUT_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
 
    print("Fichier sauvegardé:", OUTPUT_JSON)
 
 
# Point d'entrée principal pour le scraping des détails
if __name__ == "__main__":
    # Test avec 3 URLs uniquement
    offres = scrape_all_details(limit=300)
    save_to_json(offres)
 
    print("Nombre d'offres traitées:", len(offres))
