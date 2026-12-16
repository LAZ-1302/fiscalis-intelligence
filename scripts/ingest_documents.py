from pathlib import Path


from core.extractors import extract_document
from core.chunking import create_chunks
from core.vectorstore import add_chunks


BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = BASE_DIR / "data" / "documents"

SUPPORTED_EXTENSIONS = [
    ".pdf",
    ".docx",
    ".pptx",
    ".xlsx",
    ".txt"
]


def ingest_documents():

    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)

    files = [
        file for file in DOCUMENTS_DIR.iterdir()
        if file.is_file()
        and file.suffix.lower() in SUPPORTED_EXTENSIONS
    ]

    if not files:
        print("Aucun document trouvé.")
        return

    total_chunks = 0

    for file in files:

        print(f"\nProcessing: {file.name}")

        try:
            pages = extract_document(file)

            chunks = create_chunks(
                pages,
                file.name
            )

            inserted = add_chunks(chunks)

            total_chunks += inserted

            print(f"Extracted sections: {len(pages)}")
            print(f"Chunks created: {len(chunks)}")
            print(f"Chunks inserted: {inserted}")

        except Exception as error:
            print(f"Error processing {file.name}: {error}")

    print("\n==============================")
    print("DOCUMENT PROCESSING FINISHED")
    print("==============================")
    print(f"Total chunks inserted: {total_chunks}")


if __name__ == "__main__":
    ingest_documents()