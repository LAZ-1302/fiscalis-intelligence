from core.vectorstore import add_chunks, search_chunks

sample_chunks = [
    {
        "text": "L'ENCG propose une formation en management et en gestion.",
        "metadata": {
            "source": "test.txt",
            "page": 1,
            "chunk": 0
        }
    },
    {
        "text": "Les étudiants suivent des cours de comptabilité et de finance.",
        "metadata": {
            "source": "test.txt",
            "page": 2,
            "chunk": 1
        }
    }
]

count = add_chunks(sample_chunks)

print("Inserted chunks:", count)

results = search_chunks(
    "Quels sont les domaines de formation ?",
    top_k=2
)

for result in results:
    print("\nSource:", result["metadata"])
    print("Distance:", result["distance"])
    print("Text:", result["text"])