// Přepínač: zatím bez backendu
const USE_BACKEND = true;

// TADY si každý student nastaví svoje údaje (pro nasazený backend, např. na Renderu):
const PROD_BACKEND_URL = "https://vdf-games-kostak-2026.onrender.com/chat";
const STUDENT_ID = "Nicolas_Doktor_4ITE";

// Lokálně (Flask na :8000, Live Server nebo otevřený soubor) se automaticky použije lokální backend,
// na internetu (např. GitHub Pages) se použije PROD_BACKEND_URL.
const isLocal =
  window.location.protocol === "file:" ||
  window.location.hostname === "localhost" ||
  window.location.hostname === "127.0.0.1";

const BACKEND_URL = isLocal
  ? (window.location.port === "8000" ? "/chat" : "http://127.0.0.1:8000/chat")
  : PROD_BACKEND_URL;

const form = document.getElementById("question-form");
const textarea = document.getElementById("question");
const emailInput = document.getElementById("email");
const answerDiv = document.getElementById("answer");

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const text = textarea.value.trim();
  const email = emailInput.value.trim();

  if (!text) {
    answerDiv.textContent = "Nejdřív napiš dotaz.";
    return;
  }

  // vždy ukážeme "loading"
  answerDiv.textContent = "Zpracovávám dotaz…";
  form.querySelector("button").disabled = true;

  try {
    const payload = {
      message: text,
      student: STUDENT_ID,
      email: email || null
    };

    // --- FAKE MODE (bez backendu) ---
    if (!USE_BACKEND) {
      answerDiv.textContent =
        `Demo odpověď (bez serveru)\n\n` +
        `Student: ${payload.student}\n` +
        `Dotaz: ${payload.message}`;
      return;
    }

    // --- REAL MODE (s backendem) ---
    const res = await fetch(BACKEND_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await res.json().catch(() => ({}));

    if (!res.ok) {
      answerDiv.textContent = data.error
        ? `Chyba serveru (${res.status}): ${data.error}`
        : `Server vrátil chybu: ${res.status}`;
      return;
    }

    if (data.reply) {
      answerDiv.textContent = data.reply;
      textarea.value = "";
    } else if (data.error) {
      answerDiv.textContent = "Chyba serveru: " + data.error;
    } else {
      answerDiv.textContent = "Server nevrátil žádnou odpověď.";
    }
  } catch (err) {
    console.error(err);
    answerDiv.textContent = "Nepodařilo se spojit se serverem.";
  } finally {
    form.querySelector("button").disabled = false;
  }
});


