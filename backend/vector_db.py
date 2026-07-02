import os
import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer

# -----------------------------
# Load embedding model
# -----------------------------
print("Loading Sentence Transformer...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model Loaded!\n")

# -----------------------------
# Create ChromaDB Client
# -----------------------------
client = chromadb.PersistentClient(path="../chroma_db")

collection = client.get_or_create_collection(
    name="bug_reports"
)

# -----------------------------
# Process each cleaned dataset
# -----------------------------
PROCESSED_FOLDER = "../processed_data"

for file in os.listdir(PROCESSED_FOLDER):

    if file.endswith(".csv"):

        print(f"Processing {file}")

        path = os.path.join(PROCESSED_FOLDER, file)

        df = pd.read_csv(path)

        texts = df["content"].fillna("").tolist()

        embeddings = model.encode(texts)

        ids = []

        for i in range(len(texts)):
            ids.append(f"{file}_{i}")

        collection.add(

            ids=ids,

            documents=texts,

            embeddings=embeddings.tolist()

        )

print("\nAll bug reports stored in ChromaDB successfully!")