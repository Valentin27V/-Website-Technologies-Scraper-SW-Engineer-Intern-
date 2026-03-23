import requests
import json

# Amprentele tehnologiilor
SIGNATURES = {
    "Shopify": "shopify.com",
    "WordPress": "wp-content",
    "Google Analytics": "google-analytics.com",
    "Hotjar": "static.hotjar.com",
    "React": "reactroot"
}

def scan_website(domain):
    print(f"Verific acum: {domain}...")
    found_technologies = []
    try:
        # Folosim un timeout de 5 secunde si un User-Agent de baza
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(f"http://{domain}", timeout=5, headers=headers)
        html_code = response.text.lower()

        for tech_name, keyword in SIGNATURES.items():
            if keyword in html_code:
                found_technologies.append(tech_name)
    except Exception as e:
        print(f"Eroare la {domain}: {e}")
    return found_technologies

if __name__ == "__main__":
    results = {}
    try:
        with open("domains.txt", "r") as file:
            domains = file.read().splitlines()
        
        for d in domains:
            if d.strip(): # Sarim peste liniile goale
                results[d] = scan_website(d)

        with open("results.json", "w") as f:
            json.dump(results, f, indent=4)
        print("\n✅ Gata! Rezultatele sunt in results.json")
    except FileNotFoundError:
        print("❌ Eroare: Nu am gasit fisierul domains.txt pe Desktop!")
