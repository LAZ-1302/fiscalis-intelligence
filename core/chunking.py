from langchain_text_splitters import RecursiveCharacterTextSplitter
from core.config import CHUNK_SIZE, CHUNK_OVERLAP


def create_chunks(pages, filename):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = []

    for page in pages:

        text = page["text"]

        if not text.strip():
            continue

        parts = splitter.split_text(text)

        for index, part in enumerate(parts):

            chunks.append({
                "text": part,
                "metadata": {
                    "source": filename,
                    "page": page["page"],
                    "chunk": index
                }
            })

    return chunks