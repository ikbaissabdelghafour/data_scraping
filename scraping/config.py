# Configuration globale pour le scraping des emplois

# ===== Configuration pour scrape_emploi.py =====
# URL de base du site emploi.ma
BASE_URL = "https://www.emploi.ma"

# URL de la page de recherche d'emplois
SEARCH_URL = "https://www.emploi.ma/recherche-jobs-maroc/"

# En-têtes HTTP pour scrape_emploi.py
HEADERS_EMPLOI = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36 Edg/120.0"
}

# ===== Configuration pour scrape_details.py =====
# En-têtes HTTP pour simuler un navigateur et éviter le blocage
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; StudentProject/1.0)"
}

# Chemin du fichier CSV contenant les URLs des offres à scraper
INPUT_CSV = "data/brutes/urls_offres.csv"

# Chemin de sortie pour le fichier JSON avec les détails extraits
OUTPUT_JSON = "data/brutes/offres_details.json"

# ===== Configuration pour analyse_exploratoire.py =====
INPUT_JSON = "projet_emploi/data/brutes/offres_details.json"
OUTPUT_DIR = "projet_emploi/data/analysees"
RAPPORT_DIR = "projet_emploi/rapports"
