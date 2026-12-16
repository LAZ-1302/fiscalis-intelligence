import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_setting(name, default=""):
    value = os.getenv(name)

    if value:
        return value

    try:
        import streamlit as st
        return st.secrets.get(name, default)
    except Exception:
        return default


DATA_DIR = BASE_DIR / "data"
UPLOAD_DIR = DATA_DIR / "uploads"
CHROMA_DIR = DATA_DIR / "chroma"
DB_PATH = DATA_DIR / "app.db"

for d in (UPLOAD_DIR, CHROMA_DIR):
    d.mkdir(parents=True, exist_ok=True)


GROQ_API_KEY = get_setting("GROQ_API_KEY")
GROQ_MODEL = get_setting(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

ADMIN_PASSWORD = get_setting("ADMIN_PASSWORD")

EMBEDDING_MODEL = get_setting(
    "EMBEDDING_MODEL",
    "intfloat/multilingual-e5-small"
)

CHUNK_SIZE = 900
CHUNK_OVERLAP = 150
TOP_K = 5

MAX_DISTANCE = float(
    get_setting("MAX_DISTANCE", "0.175")
)