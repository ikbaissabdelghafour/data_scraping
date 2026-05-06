# Main script pour executer l'ensemble du pipeline de scraping et analyse
# Execution sequentielle : scrape URLs -> scrape details -> nettoyage -> analyse
import subprocess
import sys
import os


def run_script(script_path):
    """Execute un script Python et retojurne True si succes, False si erreur"""
    print(f"\n{'='*60}")
    print(f"Execution de : {script_path}")
    print(f"{'='*60}")
    
    result = subprocess.run([sys.executable, script_path], cwd=os.path.dirname(os.path.abspath(__file__)))
    
    if result.returncode != 0:
        print(f"Erreur lors de l'execution de {script_path}")
        return False
    
    print(f"✓ {script_path} termine avec succes")
    return True


def main():
    """Execute le pipeline complet dans l'ordre"""
    print("\n" + "="*60)
    print("DEMARRAGE DU PIPELINE COMPLET")
    print("="*60)
    
    # Liste des scripts a executer dans l'ordre
    scripts = [
        "scraping/scrape_emploi.py",      # 1. Collecte des URLs
        "scraping/scrape_details.py",     # 2. Scraping des details
        "scraping/nettoyage_textes.py",   # 3. Nettoyage des textes
        "scraping/analyse_exploratoire.py"  # 4. Analyse exploratoire
    ]
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    for script in scripts:
        script_full_path = os.path.join(base_dir, script)
        
        if not os.path.exists(script_full_path):
            print(f"Fichier non trouve : {script_full_path}")
            continue
        
        success = run_script(script_full_path)
        
        if not success:
            print(f"\nArret du pipeline suite a une erreur dans {script}")
            sys.exit(1)
    
    print("\n" + "="*60)
    print("PIPELINE TERMINE AVEC SUCCES")
    print("="*60)


if __name__ == "__main__":
    main()
