# Website Technologies Scraper 🚀

Acesta este proiectul meu pentru provocarea de **SW Engineer Intern**. Am creat un instrument simplu și eficient în Python care identifică tehnologiile utilizate de un website prin analiza codului sursă HTML.

## 🛠️ Cum funcționează?
Scriptul accesează o listă de domenii dintr-un fișier text și caută "amprente" (keywords) specifice în codul paginii. 
- **Limbaj:** Python 3
- **Librării:** `requests` pentru accesarea site-urilor și `json` pentru salvarea rezultatelor.

## 🚀 Cum se rulează?
1. Instalează librăria necesară:
   \`\`\`bash
   pip install requests
   \`\`\`
2. Pune domeniile în \`domains.txt\`.
3. Rulează scriptul:
   \`\`\`bash
   python3 main.py
   \`\`\`

## 🧠 Debate Topics

### 1. Probleme actuale și soluții
Cea mai mare limitare a implementării mele actuale este că nu poate executa JavaScript. Site-urile moderne (SPA) care încarcă conținutul dinamic ar putea să nu fie detectate corect doar prin citirea HTML-ului brut.
- **Soluție:** Pe viitor, aș folosi o librărie precum **Playwright** sau **Selenium** pentru a rula site-ul într-un browser invizibil (headless).

### 2. Scalarea la milioane de domenii
Pentru a scana milioane de site-uri în 1-2 luni, aș schimba abordarea astfel:
- **Asincronism:** Aș folosi \`asyncio\` și \`aiohttp\` pentru a procesa mii de cereri simultan.
- **Proxy-uri:** Aș folosi un serviciu de proxy-uri rotative pentru a evita blocarea IP-ului.
- **Bază de date:** În loc de JSON, aș stoca datele într-o bază de date NoSQL (ca MongoDB) pentru acces rapid și organizat.

### 3. Descoperirea tehnologiilor noi
Aș implementa un script care colectează toate URL-urile de script-uri externe (\`.js\`) de pe site-urile scanate. Dacă un script necunoscut apare pe foarte multe domenii, sistemul m-ar alerta că a găsit o posibilă tehnologie nouă care trebuie analizată și adăugată în listă.

---
*Proiect realizat cu dorința de a învăța și de a înțelege bazele Web Scraping-ului.*
