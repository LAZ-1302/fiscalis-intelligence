from core.keyword_search import search_keyword

questions = [
    "Quelles dispositions sont prévues par la loi 17-95 ?",
    "Quelles sont les obligations comptables des commerçants selon la loi 9-88 ?",
    "Quels types de formation sont cités dans la loi de finances 2026 ?",
    "Combien coûte un ordinateur portable au Maroc ?",
    "Racontez-moi une histoire amusante."
]

for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = search_keyword(question, top_k=5)

    if not results:
        print("Aucun résultat trouvé.")
        continue

    for i, result in enumerate(results, start=1):

        print(f"\n--- RESULT {i} ---")
        print("Document:", result["metadata"].get("source"))
        print("Page:", result["metadata"].get("page"))
        print("BM25 Score:", round(result["bm25_score"], 4))
        print("Text:")
        print(result["text"][:700])