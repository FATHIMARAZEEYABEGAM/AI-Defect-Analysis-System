# ==========================================================
# AI Powered Defect Analysis System
# Milestone 3 - FastAPI Backend
# ==========================================================

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer
import chromadb
import shutil
import os
import json
from datetime import datetime

# ==========================================================
# Import AI Agents
# ==========================================================

from agents.triage_agent import TriageAgent
from agents.log_analysis_agent import LogAnalysisAgent
from agents.root_cause_agent import RootCauseAgent
from agents.duplicate_agent import DuplicateDetectionAgent
from agents.remediation_agent import RemediationAgent
from agents.orchestrator import MultiAgentOrchestrator

# ==========================================================
# FastAPI Application
# ==========================================================

app = FastAPI(
    title="AI Powered Defect Analysis System",
    description="Milestone 3 - Multi-Agent AI Defect Analysis",
    version="3.0"
)

# ==========================================================
# Enable CORS
# ==========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ==========================================================
# Upload Folder
# ==========================================================

UPLOAD_FOLDER = "uploads"
REPORT_FOLDER = "reports"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)

# ==========================================================
# Load Embedding Model
# ==========================================================

print("=" * 60)
print("Loading AI Embedding Model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding Model Loaded Successfully")

# ==========================================================
# Connect ChromaDB
# ==========================================================

print("=" * 60)
print("Connecting to ChromaDB...")

client = chromadb.PersistentClient(path="../chroma_db")
collection = client.get_collection("bug_reports")

print("Connected Successfully")

# ==========================================================
# Initialize AI Agents
# ==========================================================

triage_agent = TriageAgent()
log_agent = LogAnalysisAgent()
root_cause_agent = RootCauseAgent()
duplicate_agent = DuplicateDetectionAgent()
remediation_agent = RemediationAgent()
orchestrator = MultiAgentOrchestrator()

print("=" * 60)
print("Milestone 3 AI Agents Loaded Successfully")
print("=" * 60)

# ==========================================================
# Allowed File Extensions
# ==========================================================

ALLOWED_EXTENSIONS = [
    ".txt",
    ".log",
    ".pdf",
    ".doc",
    ".docx"
]

# ==========================================================
# Validate Uploaded Files
# ==========================================================

def validate_file(filename):
    extension = os.path.splitext(filename)[1].lower()
    return extension in ALLOWED_EXTENSIONS

# ==========================================================
# Home API
# ==========================================================

@app.get("/")
def home():

    return {
        "project": "AI Powered Defect Analysis System",
        "version": "3.0",
        "milestone": "Milestone 3",
        "status": "Running",
        "embedding_model": "all-MiniLM-L6-v2",
        "vector_database": "ChromaDB",
        "framework": "FastAPI",
        "agents": [
            "Triage Agent",
            "Log Analysis Agent",
            "Root Cause Agent",
            "Duplicate Detection Agent",
            "Remediation Agent",
            "Multi-Agent Orchestrator"
        ],
        "time": str(datetime.now())
    }

# ==========================================================
# Health API
# ==========================================================

@app.get("/health")
def health():

    return {
        "status": "Healthy",
        "backend": "Running",
        "database": "Connected",
        "embedding_model": "Loaded",
        "triage_agent": "Active",
        "log_analysis_agent": "Active",
        "root_cause_agent": "Active",
        "duplicate_agent": "Active",
        "remediation_agent": "Active",
        "orchestrator": "Active"
    }

# ==========================================================
# Upload API
# ==========================================================

@app.post("/upload")
async def upload_bug(

    bug_title: str = Form(...),
    bug_description: str = Form(...),
    bug_report: UploadFile = File(...),
    log_file: UploadFile = File(...),
    stack_trace: UploadFile = File(...)

):

    try:

        # ==================================================
        # Validate Uploaded Files
        # ==================================================

        uploaded_files = [
            bug_report,
            log_file,
            stack_trace
        ]

        for file in uploaded_files:

            if not validate_file(file.filename):

                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid File Type : {file.filename}"
                )

        # ==================================================
        # Continue in Part 2
        # ==================================================
                # ==================================================
        # Save Uploaded Files
        # ==================================================

        saved_files = []

        for file in uploaded_files:

            file_path = os.path.join(
                UPLOAD_FOLDER,
                file.filename
            )

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            saved_files.append(file.filename)

        # ==================================================
        # Read Log File
        # ==================================================

        log_path = os.path.join(
            UPLOAD_FOLDER,
            log_file.filename
        )

        with open(
            log_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            log_text = file.read()

        # ==================================================
        # Read Stack Trace
        # ==================================================

        stack_path = os.path.join(
            UPLOAD_FOLDER,
            stack_trace.filename
        )

        with open(
            stack_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            stack_text = file.read()

        # ==================================================
        # Generate Query Embedding
        # ==================================================

        query_embedding = model.encode(
            bug_description
        ).tolist()

        # ==================================================
        # Search Similar Historical Bugs
        # ==================================================

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=5
        )

        documents = results["documents"][0]
        distances = results["distances"][0]

        similar_bugs = []

        for doc, distance in zip(documents, distances):

            similarity = round((1 - distance) * 100, 2)

            similar_bugs.append({

                "similarity": similarity,
                "bug": doc

            })

        # ==================================================
        # Run Triage Agent
        # ==================================================

        triage_result = triage_agent.analyze(
            bug_title,
            bug_description
        )

        # ==================================================
        # Run Log Analysis Agent
        # ==================================================

        log_result = log_agent.analyze(
            log_text,
            stack_text
        )

        # ==================================================
        # Run Root Cause Agent
        # ==================================================

        root_result = root_cause_agent.analyze(
            bug_description,
            log_result,
            similar_bugs
        )

        # ==================================================
        # Run Duplicate Detection Agent
        # ==================================================

        duplicate_result = duplicate_agent.detect_duplicates(
            similar_bugs
        )

        # ==================================================
        # Run Remediation Agent
        # ==================================================

        remediation_result = remediation_agent.generate_remediation(
            root_result["root_cause"],
            duplicate_result["duplicate_matches"]
        )

        # ==================================================
        # Continue in Part 3
        # ==================================================
                # ==================================================
        # Run Multi-Agent Orchestrator
        # ==================================================

        final_report = orchestrator.analyze_bug(

            bug_title,
            bug_description,
            log_text,
            stack_text,
            similar_bugs

        )

        # ==================================================
        # Save Report as JSON
        # ==================================================

        report_name = (

            bug_title.replace(" ", "_")

            + "_"

            + datetime.now().strftime("%Y%m%d_%H%M%S")

            + ".json"

        )

        report_path = os.path.join(

            REPORT_FOLDER,

            report_name

        )

        with open(

            report_path,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                final_report,

                file,

                indent=4

            )

        # ==================================================
        # AI Bug Summary
        # ==================================================

        bug_summary = (

            "The submitted defect was analyzed using "

            "five AI agents including "

            "Triage, Log Analysis, Root Cause, "

            "Duplicate Detection and "

            "Remediation."

        )

        # ==================================================
        # Return Final Response
        # ==================================================

        return {

            "status": "success",

            "message": "Bug Submitted Successfully!",

            "bug_title": bug_title,

            "bug_summary": bug_summary,

            "triage": triage_result,

            "log_analysis": log_result,

            "root_cause": root_result,

            "duplicate_detection": duplicate_result,

            "remediation": remediation_result,

            "similar_bugs": similar_bugs,

            "uploaded_files": saved_files,

            "analysis_report": final_report,

            "saved_report": report_path,

            "analysis_time": str(datetime.now())

        }

    # ==================================================
    # Exception Handling
    # ==================================================

    except HTTPException as e:

        raise e

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=f"Internal Server Error : {str(e)}"

        )