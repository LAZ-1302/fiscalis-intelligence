from groq import Groq

from core.config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    TOP_K,
    MAX_DISTANCE
)

from core.vectorstore import search_chunks


def generate_answer(question):

    if not GROQ_API_KEY:
        return {
            "answer": "La clé API Groq n'est pas configurée.",
            "sources": []
        }

    # 1. Retrieve documents
    results = search_chunks(question, top_k=TOP_K)

    if not results:
        return {
            "answer": "Aucune information pertinente trouvée dans les documents.",
            "sources": []
        }

    # 2. Relevance filtering
    relevant_results = [
        result for result in results
        if result["distance"] <= MAX_DISTANCE
    ]

    if not relevant_results:
        return {
            "answer": (
                "Je suis désolé, mais les documents disponibles "
                "ne contiennent pas suffisamment d'informations "
                "pour répondre à cette question."
            ),
            "sources": []
        }

    # 3. Build context
    context_parts = []

    for i, result in enumerate(relevant_results, start=1):

        metadata = result["metadata"]

        context_parts.append(
            f"""
Source {i}:
Document: {metadata.get('source', 'Inconnu')}
Page: {metadata.get('page', 'Inconnue')}

Content:
{result['text']}
"""
        )

    context = "\n\n".join(context_parts)

    # 4. Generate answer
    client = Groq(api_key=GROQ_API_KEY)

    prompt = f"""
Tu es ENCG AI Assistant, un assistant pédagogique
destiné aux étudiants de l'ENCG.

RÈGLES IMPORTANTES:

1. Réponds principalement en français.
2. Utilise exclusivement les informations du contexte.
3. N'invente aucune information.
4. Si le contexte ne permet pas de répondre,
   indique que l'information n'est pas disponible.
5. Ne complète jamais les informations avec tes connaissances externes.
6. Cite les documents et les pages utilisés.
7. Réponds clairement et de manière structurée.

CONTEXTE:
{context}

QUESTION:
{question}

RÉPONSE:
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": "Tu es un assistant pédagogique précis et fiable."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content

    # 5. Return only relevant sources
    sources = []

    for result in relevant_results:

        metadata = result["metadata"]

        sources.append({
            "document": metadata.get("source"),
            "page": metadata.get("page"),
            "distance": result["distance"],
            "similarity": result["similarity"]
        })

    return {
        "answer": answer,
        "sources": sources
    }