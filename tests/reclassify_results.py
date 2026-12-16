import json
from pathlib import Path
from collections import Counter

results_path = Path("tests/evaluation_results.json")

with open(results_path, "r", encoding="utf-8") as f:
    results = json.load(f)

def is_abstention(answer):

    if not answer:
        return True

    text = answer.lower()

    phrases = [
        "ne contiennent pas suffisamment d'informations",
        "n'est pas disponible",
        "n’est pas disponible",
        "aucune information pertinente",
        "aucune information disponible",
        "information demandée n’est pas disponible",
        "information demandée n'est pas disponible",
        "je suis désolé"
    ]

    return any(p in text for p in phrases)


# Reclassify old results without calling Groq
for item in results:

    answer = item.get("answer", "")
    sources = item.get("sources", [])

    if item.get("error"):
        item["actual_status"] = "error"

    elif is_abstention(answer):
        item["actual_status"] = "abstain"

    else:
        item["actual_status"] = "answer"

    item["retrieval_status"] = (
        "retrieved" if sources else "no_retrieval"
    )


# Save a backup before updating
backup_path = results_path.with_suffix(".json.bak")

with open(backup_path, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=4)

with open(results_path, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=4)


print("===== RECLASSIFICATION RESULTS =====")
print("Total:", len(results))

print("\nAnswer status:")
print(Counter(x["actual_status"] for x in results))

print("\nRetrieval status:")
print(Counter(x["retrieval_status"] for x in results))

print("\nBackup created:", backup_path)