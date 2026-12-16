import re
from rank_bm25 import BM25Okapi

from core.vectorstore import collection


def tokenize(text):
    return re.findall(r"\w+", text.lower())


def search_keyword(query, top_k=5):

    data = collection.get(
        include=["documents", "metadatas"]
    )

    documents = data["documents"]
    metadatas = data["metadatas"]

    if not documents:
        return []

    tokenized_corpus = [
        tokenize(doc)
        for doc in documents
    ]

    bm25 = BM25Okapi(tokenized_corpus)

    query_tokens = tokenize(query)

    scores = bm25.get_scores(query_tokens)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    results = []

    for index in ranked_indices[:top_k]:

        if scores[index] <= 0:
            continue

        results.append({
            "text": documents[index],
            "metadata": metadatas[index],
            "bm25_score": float(scores[index])
        })

    return results
