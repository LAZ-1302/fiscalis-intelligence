from core.rag import generate_answer


test_questions = [
    {
        "category": "QUESTION WITH ANSWER",
        "question": "Quels sont les domaines de formation ?"
    },
    {
        "category": "QUESTION WITHOUT ANSWER",
        "question": "Quel est le prix d'un billet d'avion pour Paris ?"
    },
    {
        "category": "UNRELATED QUESTION",
        "question": "Comment préparer une pizza ?"
    }
]


for test in test_questions:

    print("\n" + "=" * 60)
    print(test["category"])
    print("=" * 60)

    print("Question:", test["question"])

    result = generate_answer(test["question"])

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    if result["sources"]:
        for source in result["sources"]:
            print(source)
    else:
        print("No sources found.")