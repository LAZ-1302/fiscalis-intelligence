import json
import time
from pathlib import Path

from core.rag import generate_answer


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
QUESTIONS_FILE = Path(__file__).parent / "evaluation_questions.json"
RESULTS_FILE = Path(__file__).parent / "evaluation_results.json"


def load_questions():
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def is_abstention(answer):

    if not answer:
        return True

    text = answer.lower()

    abstention_phrases = [
        "ne contiennent pas suffisamment d'informations",
        "n'est pas disponible",
        "n’est pas disponible",
        "aucune information pertinente",
        "aucune information disponible",
        "information demandée n’est pas disponible",
        "information demandée n'est pas disponible",
        "je suis désolé"
    ]

    return any(
        phrase in text
        for phrase in abstention_phrases
    )
def evaluate():

    questions = load_questions()
    results = []

    total = len(questions)

    answer_expected = 0
    answer_retrieved = 0

    abstain_expected = 0
    abstain_correct = 0

    errors = 0

    print("\n" + "=" * 65)
    print("ENCG AI ASSISTANT - RAG EVALUATION")
    print("=" * 65)

    print(f"Total questions: {total}\n")

    for index, item in enumerate(questions, start=1):

        question = item["question"]
        category = item["category"]
        expected = item["expected_status"]

        print("-" * 65)
        print(f"[{index}/{total}] Category: {category}")
        print(f"Question: {question}")

        start_time = time.time()

        try:
            response = generate_answer(question)

            answer = response.get("answer", "")
            sources = response.get("sources", [])

            has_sources = len(sources) > 0

          
            actual_status =  "abstain" if is_abstention(answer) else "answer"


            duration = round(time.time() - start_time, 2)

            # Evaluate expected answers
            if expected == "answer":

                answer_expected += 1

                if has_sources:
                    answer_retrieved += 1

            # Evaluate questions requiring abstention
            elif expected == "abstain":

                abstain_expected += 1

                if not has_sources:
                    abstain_correct += 1

            result = {
                "id": item["id"],
                "category": category,
                "question": question,
                "expected_status": expected,
                "actual_status": actual_status,
                "answer": answer,
                "sources": sources,
                "has_sources": has_sources,
                "duration_seconds": duration,
                "error": None
            }

            print(f"Actual status: {actual_status}")
            print(f"Sources found: {len(sources)}")
            print(f"Duration: {duration}s")

        except Exception as error:

            errors += 1

            result = {
                "id": item["id"],
                "category": category,
                "question": question,
                "expected_status": expected,
                "actual_status": "error",
                "answer": None,
                "sources": [],
                "has_sources": False,
                "duration_seconds": None,
                "error": str(error)
            }

            print("ERROR:", error)

        results.append(result)

    # Save detailed results
    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

    # Calculate metrics
    answer_retrieval_rate = (
        answer_retrieved / answer_expected * 100
        if answer_expected else 0
    )

    abstention_accuracy = (
        abstain_correct / abstain_expected * 100
        if abstain_expected else 0
    )

    print("\n" + "=" * 65)
    print("FINAL EVALUATION RESULTS")
    print("=" * 65)

    print(f"Total questions: {total}")
    print(f"Errors: {errors}")

    print("\nANSWERABLE QUESTIONS")
    print(f"Expected: {answer_expected}")
    print(f"Retrieved successfully: {answer_retrieved}")
    print(f"Retrieval rate: {answer_retrieval_rate:.2f}%")

    print("\nQUESTIONS WITHOUT ANSWERS")
    print(f"Expected abstentions: {abstain_expected}")
    print(f"Correct abstentions: {abstain_correct}")
    print(f"Abstention accuracy: {abstention_accuracy:.2f}%")

    print("\nPARTIAL QUESTIONS")
    partial_count = sum(
        1 for item in questions
        if item["expected_status"] == "partial"
    )
    print(f"Questions requiring manual evaluation: {partial_count}")

    print("\n" + "=" * 65)
    print(f"Detailed results saved to: {RESULTS_FILE}")
    print("=" * 65)


if __name__ == "__main__":
    evaluate()