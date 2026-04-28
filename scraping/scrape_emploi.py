# Module de scraping des URLs des offres d'emploi
# Collecte les liens des offres depuis les pages de recherche
from bs4 import BeautifulSoup
import pandas as pd
import time
import requests
import random
import os
from urllib.parse import urljoin

# URL de base du site emploi.ma
BASE_URL = "https://www.emploi.ma"
# URL de la page de recherche d'emplois
SEARCH_URL = "https://www.emploi.ma/recherche-jobs-maroc/"

# En-têtes HTTP pour simuler un navigateur moderne
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36 Edg/120.0"
}


# Récupère le contenu HTML d'une page web
def get_page(url):
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        return response.text

    else:
        print("Erreur:", response.status_code)
        return None


# Extrait les URLs des offres d'emploi depuis le HTML d'une page
def extract_offer_urls(html):
    soup = BeautifulSoup(html, "html.parser")
    urls = []

    links = soup.find_all("a", href=True)
    print(f"  Total links found: {len(links)}")

    for link in links:
        href = link["href"]

        if "/offre-emploi-maroc/" in href:
            full_url = urljoin(BASE_URL, href)
            urls.append(full_url)

    urls = list(set(urls))
    print(f"  Offer URLs extracted: {len(urls)}")
    return urls


# Scrape plusieurs pages de résultats pour collecter les URLs des offres
def scrape_multiple_pages(max_pages=28):
    all_urls = []

    for page in range(max_pages):
        url = SEARCH_URL + f"?page={page}"
        print(f"\nScraping page {page + 1}/{max_pages}: {url}")

        html = get_page(url)

        if html:
            print(f"  HTML received: {len(html)} characters")
            urls = extract_offer_urls(html)
            print(f"  Found {len(urls)} offer URLs on this page")
            all_urls.extend(urls)
        else:
            print("  ERROR: No HTML received")

        delay = random.uniform(2, 5)
        print(f"  Pause: {round(delay, 2)} secondes")
        time.sleep(delay)

    all_urls = list(set(all_urls))
    print(f"\n{'='*50}")
    print(f"Total unique URLs collected: {len(all_urls)}")
    print(f"{'='*50}")
    return all_urls


# Sauvegarde la liste des URLs dans un fichier CSV
def save_urls_to_csv(urls):
    print(f"\nSaving {len(urls)} URLs to CSV...")
    if len(urls) == 0:
        print("WARNING: No URLs to save!")
        return
    
    df = pd.DataFrame(urls, columns=["url_offre"])
    output_dir = "projet_emploi/data/brutes/"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "urls_offres.csv")
    df.to_csv(output_path, index=False, encoding="utf-8-sig")
    print(f"Fichier sauvegardé: {output_path}")
    print(f"  - {len(urls)} URLs written to CSV")


# Point d'entrée principal du script de collecte des URLs
if __name__ == "__main__":
    urls = scrape_multiple_pages(max_pages=28)
    save_urls_to_csv(urls)
    print("Nombre total d'URLs collectées:", len(urls))