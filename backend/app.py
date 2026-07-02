from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer
import chromadb
import shutil
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

print("Loading AI Model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Connecting to ChromaDB...")
client = chromadb.PersistentClient(path="../chroma_db")
collection = client.get_collection("bug_reports")

print("System Ready!")

@app.post("/upload")
async def upload_bug(
    bug_title: str = Form(...),
    bug_description: str = Form(...),
    bug_report: UploadFile = File(...),
    log_file: UploadFile = File(...),
    stack_trace: UploadFile = File(...)
):

    # Save uploaded files
    for file in [bug_report, log_file, stack_trace]:
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

    # Generate embedding
    query_embedding = model.encode(bug_description).tolist()

    # Search similar bugs
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    similar_bugs = []

    docs = results["documents"][0]
    distances = results["distances"][0]

    for doc, distance in zip(docs, distances):
        similarity = round((1 - distance) * 100, 2)

        similar_bugs.append({
            "similarity": similarity,
            "bug": doc
        })

    return {
        "message": "Bug Submitted Successfully",
        "similar_bugs": similar_bugs
    }