from sentence_transformers import SentenceTransformer
from core.config import EMBEDDING_MODEL

_model = None


def get_model():
    global _model

    if _model is None:
        print("Loading embedding model...")
        _model = SentenceTransformer(EMBEDDING_MODEL)

    return _model


def embed_documents(texts):
    model = get_model()

    texts = ["passage: " + text for text in texts]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )

    return embeddings.tolist()


def embed_query(query):
    model = get_model()

    embedding = model.encode(
        ["query: " + query],
        normalize_embeddings=True
    )

    return embedding[0].tolist()