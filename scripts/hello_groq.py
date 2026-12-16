from groq import Groq
from core.config import GROQ_API_KEY, GROQ_MODEL

assert GROQ_API_KEY, "GROQ_API_KEY missing in .env"
client = Groq(api_key=GROQ_API_KEY)
r = client.chat.completions.create(
    model=GROQ_MODEL,
    messages=[{"role": "user", "content": "Réponds juste: OK"}],
    max_tokens=500,
)
print("Modèle:", GROQ_MODEL)
print("Réponse:", r.choices[0].message.content)