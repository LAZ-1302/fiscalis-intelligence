import chromadb
import hashlib

from core.config import CHROMA_DIR
from core.embeddings import embed_documents, embed_query


client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)

collection = client.get_or_create_collection(
    name="encg_documents_clean",
    metadata={"hnsw:space": "cosine"}
)


def generate_chunk_id(chunk):
    """
    Generate a deterministic ID for each chunk.
    The same document and chunk will always have the same ID.
    """
    source = chunk["metadata"].get("source", "")
    page = str(chunk["metadata"].get("page", ""))
    text = chunk["text"]

    unique_content = f"{source}|{page}|{text}"

    return hashlib.sha256(
        unique_content.encode("utf-8")
    ).hexdigest()


def add_chunks(chunks):

    if not chunks:
        return 0

    ids = [generate_chunk_id(chunk) for chunk in chunks]

    # Check existing IDs
    existing = collection.get(
        ids=ids,
        include=[]
    )

    existing_ids = set(existing["ids"])

    # Keep only new chunks
    new_chunks = [
        chunk
        for chunk, chunk_id in zip(chunks, ids)
        if chunk_id not in existing_ids
    ]

    if not new_chunks:
        return 0

    new_ids = [
        generate_chunk_id(chunk)
        for chunk in new_chunks
    ]

    texts = [
        chunk["text"]
        for chunk in new_chunks
    ]

    embeddings = embed_documents(texts)

    metadatas = [
        chunk["metadata"]
        for chunk in new_chunks
    ]

    collection.add(
        ids=new_ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(new_chunks)


def search_chunks(query, top_k=5):

    total_documents = collection.count()

    if total_documents == 0:
        return []

    query_embedding = embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_documents)
    )

    documents = []

    if not results["documents"] or not results["documents"][0]:
        return []

    for i, text in enumerate(results["documents"][0]):

        distance = results["distances"][0][i]

        similarity = 1 - distance

        documents.append({
            "text": text,
            "metadata": results["metadatas"][0][i],
            "distance": distance,
            "similarity": similarity
        })

    return documents
