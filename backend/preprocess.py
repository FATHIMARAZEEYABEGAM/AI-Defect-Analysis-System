import pandas as pd
import os

# -----------------------------
# Dataset Folder
# -----------------------------
DATASET_FOLDER = "../datasets"

# Output Folder
OUTPUT_FOLDER = "../processed_data"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Possible column names
TITLE_COLUMNS = ["title", "summary", "bug_title", "short_desc"]
DESCRIPTION_COLUMNS = ["description", "desc", "bug_description", "details", "text"]

# Process each CSV file
for file in os.listdir(DATASET_FOLDER):

    if file.endswith(".csv"):

        filepath = os.path.join(DATASET_FOLDER, file)

        print(f"\nReading: {file}")

        df = pd.read_csv(filepath, encoding="utf-8", low_memory=False)

        df.columns = [col.lower().strip() for col in df.columns]

        title_col = None
        desc_col = None

        for col in TITLE_COLUMNS:
            if col in df.columns:
                title_col = col
                break

        for col in DESCRIPTION_COLUMNS:
            if col in df.columns:
                desc_col = col
                break

        if title_col is None or desc_col is None:
            print("Required columns not found!")
            print(df.columns)
            continue

        df = df[[title_col, desc_col]]

        df = df.fillna("")

        df["content"] = df[title_col] + "\n\n" + df[desc_col]

        df = df[["content"]]

        output_file = os.path.join(
            OUTPUT_FOLDER,
            file.replace(".csv", "_processed.csv")
        )

        df.to_csv(output_file, index=False)

        print("Saved:", output_file)

print("\nAll datasets processed successfully!")