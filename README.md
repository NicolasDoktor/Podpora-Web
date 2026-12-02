# VDF-GAMES-DOKTOR
VDF Games Support Solution s napojením na Google Gemini API.

## Spuštění na libovolném PC (z GitHubu)

1. Naklonuj repozitář a přejdi do složky projektu:
   ```bash
   git clone <URL_TVEHO_REPOZITARE>
   cd Podpora-Web-main
   ```

2. Nainstaluj závislosti (doporučeno ve virtuálním prostředí):
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux / macOS:
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

3. Vytvoř si zdarma Gemini API klíč v [Google AI Studio](https://aistudio.google.com/apikey).

4. Zkopíruj `.env.example` jako `.env` a vlož do něj svůj API klíč:
   ```env
   GEMINI_API_KEY=sem_vloz_svuj_klic
   GEMINI_MODEL=gemini-4-hydrogen
   ```
   > **Důležité:** Soubor `.env` je v `.gitignore` – nikdy svůj API klíč nenahrávej na GitHub.

5. Spusť backend:
   ```bash
   python app.py
   ```

6. Otevři v prohlížeči adresu [http://127.0.0.1:8000](http://127.0.0.1:8000), napiš dotaz a odešli ho.

## Nasazení na internet (Render + GitHub Pages)

- **Backend (Render):** Nasaď tento repozitář na Render (`gunicorn app:app`) a v nastavení služby přidej environment variable `GEMINI_API_KEY`.
- **Frontend (GitHub Pages):** V souboru `script.js` uprav `PROD_BACKEND_URL` na URL svého Render backendu (např. `https://tvoje-sluzba.onrender.com/chat`).
