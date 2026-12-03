import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from google import genai

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

app = Flask(__name__)

# Pro školní projekt povolíme CORS všude (později se dá zpřísnit)
CORS(app)

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5 Flash-Lite").strip() or "gemini-3.5 Flash-Lite"
SYSTEM_INSTRUCTION = (
    "Jsi přátelský a stručný asistent technické podpory herního studia VDF Games. "
    "Odpovídej česky, věcně a srozumitelně. Pomáhej hráčům řešit problémy "
    "se spuštěním hry, aktualizacemi, pády, připojením nebo účtem. "
    "Pokud potřebuješ víc informací (např. operační systém, chybovou hlášku nebo verzi hry), "
    "slušně se na ně zeptej."
)


def get_gemini_client():
    """Create a Gemini API client from the configured environment variable."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None
    return genai.Client(api_key=api_key)


@app.get("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/style.css")
def styles():
    return send_from_directory(BASE_DIR, "style.css")


@app.get("/script.js")
def script():
    return send_from_directory(BASE_DIR, "script.js")


@app.get("/health")
def health():
    return "VDF Support Backend is running"


@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()

    if not message:
        return jsonify({"error": "message is required"}), 400

    client = get_gemini_client()
    if client is None:
        return jsonify({
            "error": "Na serveru chybí GEMINI_API_KEY. Nastav ho v souboru .env nebo v proměnných prostředí."
        }), 500

    try:
        # Správné volání oficiálního google-genai SDK
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=message,
            config={
                "system_instruction": SYSTEM_INSTRUCTION,
            },
        )
        
        reply = (response.text or "").strip()
        if not reply:
            return jsonify({"error": "AI API nevrátilo žádný text."}), 502
            
        return jsonify({"reply": reply})
        
    except Exception:
        app.logger.exception("Chyba při volání Gemini API")
        return jsonify({"error": "Nepodařilo se získat odpověď od AI API."}), 502


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port, debug=True)
