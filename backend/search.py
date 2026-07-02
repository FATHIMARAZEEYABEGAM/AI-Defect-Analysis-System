import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
print("Loading model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path="../chroma_db")
collection = client.get_collection("bug_reports")

print("Connected to ChromaDB!")

while True:

    query = input("\nEnter Bug Description (or type exit): ")

    if query.lower() == "exit":
        break

    # Convert query into embedding
    query_embedding = model.encode(query).tolist()

    # Search similar bugs
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    print("\n========== Similar Bugs ==========\n")

    documents = results["documents"][0]

    distances = results["distances"][0]

    for i in range(len(documents)):

        similarity = round((1 - distances[i]) * 100, 2)

        print(f"Result {i+1}")
        print(f"Similarity : {similarity}%")
        print(documents[i][:500])
        print("-" * 60)