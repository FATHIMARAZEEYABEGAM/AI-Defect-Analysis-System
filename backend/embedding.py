import os
import pandas as pd
from sentence_transformers import SentenceTransformer

# Folder containing processed CSV files
PROCESSED_FOLDER = "../processed_data"

# Folder to save embeddings
EMBEDDING_FOLDER = "../embeddings"

os.makedirs(EMBEDDING_FOLDER, exist_ok=True)

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model loaded successfully!\n")

for file in os.listdir(PROCESSED_FOLDER):

    if file.endswith(".csv"):

        path = os.path.join(PROCESSED_FOLDER, file)

        print(f"Processing {file}")

        df = pd.read_csv(path)

        texts = df["content"].fillna("").tolist()

        embeddings = model.encode(texts, show_progress_bar=True)

        output_path = os.path.join(
            EMBEDDING_FOLDER,
            file.replace(".csv", "_embeddings.npy")
        )

        import numpy as np
        np.save(output_path, embeddings)

        print("Saved:", output_path)

print("\nAll embeddings generated successfully!")