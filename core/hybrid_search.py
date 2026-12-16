from core.vectorstore import search_chunks
from core.keyword_search import search_keyword


def reciprocal_rank_fusion(
    semantic_results,
    keyword_results,
    k=60
):

    fused_scores = {}
    documents = {}

    # Semantic ranking
    for rank, result in enumerate(semantic_results, start=1):

        key = (
            result["metadata"].get("source"),
            result["metadata"].get("page"),
            result["text"]
        )

        fused_scores[key] = fused_scores.get(key, 0) + 1 / (k + rank)
        documents[key] = result

    # Keyword ranking
    for rank, result in enumerate(keyword_results, start=1):

        key = (
            result["metadata"].get("source"),
            result["metadata"].get("page"),
            result["text"]
        )

        fused_scores[key] = fused_scores.get(key, 0) + 1 / (k + rank)
        documents[key] = result

    ranked_keys = sorted(
        fused_scores,
        key=lambda x: fused_scores[x],
        reverse=True
    )

    results = []

    for key in ranked_keys:

        result = documents[key].copy()

        result["rrf_score"] = fused_scores[key]

        results.append(result)

    return results


def search_hybrid(query, top_k=5):

    semantic_results = search_chunks(
        query,
        top_k=top_k
    )

    keyword_results = search_keyword(
        query,
        top_k=top_k
    )

    return reciprocal_rank_fusion(
        semantic_results,
        keyword_results
    )[:top_k]