# ==========================================================
# AI Powered Defect Analysis System
# Milestone 2 - FastAPI Backend
# ==========================================================

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer
import chromadb
import shutil
import os
from datetime import datetime

# ==========================================================
# Import AI Agents
# ==========================================================

from agents.triage_agent import TriageAgent
from agents.log_analysis_agent import LogAnalysisAgent
from agents.orchestrator import Orchestrator

# ==========================================================
# FastAPI Application
# ==========================================================

app = FastAPI(

    title="AI Powered Defect Analysis System",

    description="Milestone 2 - Multi-Agent AI Defect Analysis",

    version="2.0"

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

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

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

orchestrator = Orchestrator()

print("=" * 60)
print("System Ready")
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

        "version": "2.0",

        "milestone": "Milestone 2",

        "status": "Running",

        "embedding_model": "all-MiniLM-L6-v2",

        "vector_database": "ChromaDB",

        "framework": "FastAPI",

        "agents": [

            "Triage Agent",

            "Log Analysis Agent",

            "Multi-Agent Orchestrator"

        ],

        "time": str(datetime.now())

    }

# ==========================================================
# Health Check API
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

        "orchestrator": "Active"

    }

# ==========================================================
# Upload Bug API
# (Continues in Part 2)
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
        # Save Uploaded Files
        # ==================================================

        saved_files = []

        for file in uploaded_files:

            file_path = os.path.join(

                UPLOAD_FOLDER,

                file.filename

            )

            with open(file_path, "wb") as buffer:

                shutil.copyfileobj(

                    file.file,

                    buffer

                )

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
        # Generate Embedding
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

        for doc, distance in zip(

            documents,

            distances

        ):

            similarity = round(

                (1 - distance) * 100,

                2

            )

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
        # Continue in Part 3
        # ==================================================
                # ==================================================
        # Multi-Agent Orchestrator
        # ==================================================

        final_report = orchestrator.combine(

            bug_title=bug_title,

            bug_description=bug_description,

            triage_result=triage_result,

            log_result=log_result,

            similar_bugs=similar_bugs

        )

        # ==================================================
        # Save Analysis Report
        # ==================================================

        report_path = orchestrator.save_report(final_report)

        # ==================================================
        # AI Bug Summary
        # ==================================================

        bug_summary = (
            "The submitted bug has been analyzed using the "
            "Triage Agent, Log Analysis Agent and semantic "
            "search over historical defects."
        )

        # ==================================================
        # Root Cause Analysis
        # ==================================================

        root_cause = [

            triage_result["reasoning"],

            log_result["reasoning"]

        ]

        # ==================================================
        # AI Suggested Resolution
        # ==================================================

        recommended_solution = [

            "Verify the identified failure point.",

            "Fix the detected exception.",

            "Review the affected component.",

            "Compare with similar historical bugs.",

            "Retest the application after applying the fix."

        ]

        # ==================================================
        # Return Final JSON Response
        # ==================================================

        return {

            "status": "success",

            "message": "Bug Submitted Successfully!",

            "bug_title": bug_title,

            "bug_summary": bug_summary,

            "errors_detected": [

                log_result["exception_type"],

                log_result["error_category"]

            ],

            "root_cause": root_cause,

            "ai_prediction": {

                "severity": triage_result["severity"],

                "priority": triage_result["priority"],

                "confidence": triage_result["confidence"],

                "risk_level": (

                    "High"

                    if triage_result["severity"] == "Critical"

                    else "Medium"

                ),

                "estimated_fix_time": (

                    "2-4 Hours"

                    if triage_result["severity"] == "Critical"

                    else "1-2 Days"

                )

            },

            "affected_component":

                triage_result["affected_component"],

            "reasoning":

                triage_result["reasoning"],

            "exception_type":

                log_result["exception_type"],

            "failure_point":

                log_result["failure_point"],

            "affected_code_path":

                log_result["affected_code_path"],

            "error_category":

                log_result["error_category"],

            "recommended_solution":

                recommended_solution,

            "uploaded_files":

                saved_files,

            "similar_bugs":

                similar_bugs,

            "analysis_report":

                final_report,

            "saved_report":

                report_path,

            "analysis_time":

                str(datetime.now())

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