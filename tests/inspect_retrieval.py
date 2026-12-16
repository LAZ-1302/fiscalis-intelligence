from core.vectorstore import search_chunks

questions = {
    4: "Quelles dispositions sont prévues par la loi 17-95 ?",
    13: "Quels types de formation sont cités dans la loi de finances 2026 ?",
    14: "De quoi parle la réglementation relative aux sociétés anonymes ?",
    24: "Combien coûte un ordinateur portable au Maroc ?",
    30: "Racontez-moi une histoire amusante."
}

for question_id, question in questions.items():

    print("\n" + "=" * 70)
    print(f"QUESTION {question_id}: {question}")
    print("=" * 70)

    results = search_chunks(question, top_k=5)

    for i, result in enumerate(results, start=1):

        metadata = result["metadata"]

        print(f"\n--- RESULT {i} ---")
        print("Document:", metadata.get("source"))
        print("Page:", metadata.get("page"))
        print("Distance:", round(result["distance"], 4))
        print("Similarity:", round(result["similarity"], 4))
        print("Text:")
        print(result["text"])
        print("-" * 50)