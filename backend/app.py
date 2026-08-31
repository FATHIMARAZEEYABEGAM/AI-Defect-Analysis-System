# ==========================================================
# AI Powered Defect Analysis System
# Milestone 4 - FastAPI Backend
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
# Import Milestone 4 Analytics
# ==========================================================

from analytics.analytics_api import router as analytics_router


# ==========================================================
# FastAPI Application
# ==========================================================

app = FastAPI(

    title="AI Powered Defect Analysis System",

    description=(
        "Milestone 4 - Multi-Agent AI "
        "Defect Analysis and Pattern Analytics"
    ),

    version="4.0"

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
# Register Analytics Router
# ==========================================================

app.include_router(

    analytics_router

)


# ==========================================================
# Upload and Report Folders
# ==========================================================

UPLOAD_FOLDER = "uploads"

REPORT_FOLDER = "reports"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

os.makedirs(
    REPORT_FOLDER,
    exist_ok=True
)


# ==========================================================
# Load Embedding Model
# ==========================================================

print("=" * 60)

print("Loading AI Embedding Model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Embedding Model Loaded Successfully")


# ==========================================================
# Connect ChromaDB
# ==========================================================

print("=" * 60)

print("Connecting to ChromaDB...")

client = chromadb.PersistentClient(

    path="../chroma_db"

)

try:

    collection = client.get_collection(
        "bug_reports"
    )

except Exception:

    print(
        "bug_reports collection not found."
    )

    print(
        "Creating bug_reports collection..."
    )

    collection = client.get_or_create_collection(

        name="bug_reports"

    )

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

print(
    "Milestone 4 AI Agents Loaded Successfully"
)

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
# Validate Uploaded File
# ==========================================================

def validate_file(filename):

    if not filename:

        return False

    extension = os.path.splitext(
        filename
    )[1].lower()

    return extension in ALLOWED_EXTENSIONS


# ==========================================================
# Home API
# ==========================================================

@app.get("/")
def home():

    return {

        "project":
            "AI Powered Defect Analysis System",

        "version":
            "4.0",

        "milestone":
            "Milestone 4",

        "status":
            "Running",

        "embedding_model":
            "all-MiniLM-L6-v2",

        "vector_database":
            "ChromaDB",

        "framework":
            "FastAPI",

        "agents": [

            "Triage Agent",

            "Log Analysis Agent",

            "Root Cause Agent",

            "Duplicate Detection Agent",

            "Remediation Agent",

            "Multi-Agent Orchestrator"

        ],

        "milestone_4_modules": [

            "Defect Pattern Analytics",

            "Knowledge Base Growth",

            "End-to-End Testing",

            "Technical Documentation"

        ],

        "analytics_endpoints": [

            "/analytics/summary",

            "/analytics/components",

            "/analytics/severity",

            "/analytics/root-causes"

        ],

        "time":
            str(datetime.now())

    }


# ==========================================================
# Health Check API
# ==========================================================

@app.get("/health")
def health():

    return {

        "status":
            "Healthy",

        "backend":
            "Running",

        "database":
            "Connected",

        "embedding_model":
            "Loaded",

        "triage_agent":
            "Active",

        "log_analysis_agent":
            "Active",

        "root_cause_agent":
            "Active",

        "duplicate_agent":
            "Active",

        "remediation_agent":
            "Active",

        "orchestrator":
            "Active",

        "analytics":
            "Active"

    }


# ==========================================================
# Upload Bug API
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
        # 1. Validate Uploaded Files
        # ==================================================

        uploaded_files = [

            bug_report,

            log_file,

            stack_trace

        ]

        for file in uploaded_files:

            if not validate_file(
                file.filename
            ):

                raise HTTPException(

                    status_code=400,

                    detail=(
                        f"Invalid File Type: "
                        f"{file.filename}"
                    )

                )


        # ==================================================
        # 2. Save Uploaded Files
        # ==================================================

        saved_files = []

        for file in uploaded_files:

            safe_filename = os.path.basename(
                file.filename
            )

            file_path = os.path.join(

                UPLOAD_FOLDER,

                safe_filename

            )

            with open(

                file_path,

                "wb"

            ) as buffer:

                shutil.copyfileobj(

                    file.file,

                    buffer

                )

            saved_files.append(
                safe_filename
            )


        # ==================================================
        # 3. Read Log File
        # ==================================================

        log_path = os.path.join(

            UPLOAD_FOLDER,

            os.path.basename(
                log_file.filename
            )

        )

        with open(

            log_path,

            "r",

            encoding="utf-8",

            errors="ignore"

        ) as file:

            log_text = file.read()


        # ==================================================
        # 4. Read Stack Trace
        # ==================================================

        stack_path = os.path.join(

            UPLOAD_FOLDER,

            os.path.basename(
                stack_trace.filename
            )

        )

        with open(

            stack_path,

            "r",

            encoding="utf-8",

            errors="ignore"

        ) as file:

            stack_text = file.read()


        # ==================================================
        # 5. Generate Query Embedding
        # ==================================================

        query_embedding = model.encode(

            bug_description

        ).tolist()


        # ==================================================
        # 6. Search Historical Bugs
        # ==================================================

        similar_bugs = []

        try:

            results = collection.query(

                query_embeddings=[
                    query_embedding
                ],

                n_results=5

            )

            documents = (
                results.get(
                    "documents",
                    [[]]
                )[0]
            )

            distances = (
                results.get(
                    "distances",
                    [[]]
                )[0]
            )

            for doc, distance in zip(

                documents,

                distances

            ):

                similarity = round(

                    max(
                        0,
                        min(
                            100,
                            (1 - distance) * 100
                        )
                    ),

                    2

                )

                similar_bugs.append({

                    "similarity":
                        similarity,

                    "bug":
                        doc

                })

        except Exception as error:

            print(
                "ChromaDB search error:",
                error
            )


        # ==================================================
        # 7. Run Triage Agent
        # ==================================================

        triage_result = triage_agent.analyze(

            bug_title,

            bug_description

        )


        # ==================================================
        # 8. Run Log Analysis Agent
        # ==================================================

        log_result = log_agent.analyze(

            log_text,

            stack_text

        )


        # ==================================================
        # 9. Run Root Cause Agent
        # ==================================================

        root_result = root_cause_agent.analyze(

            bug_description,

            log_result,

            similar_bugs

        )


        # ==================================================
        # 10. Run Duplicate Detection Agent
        # ==================================================

        duplicate_result = (
            duplicate_agent.detect_duplicates(

                similar_bugs

            )
        )


        # ==================================================
        # 11. Run Remediation Agent
        # ==================================================

        remediation_result = (
            remediation_agent.generate_remediation(

                root_result.get(
                    "root_cause",
                    "Unknown Root Cause"
                ),

                duplicate_result.get(
                    "duplicate_matches",
                    []
                )

            )
        )


        # ==================================================
        # 12. Run Multi-Agent Orchestrator
        # ==================================================

        try:

            final_report = orchestrator.analyze_bug(

                bug_title,

                bug_description,

                log_text,

                stack_text,

                similar_bugs

            )

        except Exception as error:

            print(
                "Orchestrator error:",
                error
            )

            final_report = {

                "triage":
                    triage_result,

                "log_analysis":
                    log_result,

                "root_cause":
                    root_result,

                "duplicate_detection":
                    duplicate_result,

                "remediation":
                    remediation_result

            }


        # ==================================================
        # 13. Add All Milestone 3 Results
        # ==================================================

        final_report["triage"] = triage_result

        final_report["log_analysis"] = log_result

        final_report["root_cause"] = root_result

        final_report["duplicate_detection"] = (
            duplicate_result
        )

        final_report["remediation"] = (
            remediation_result
        )

        final_report["similar_bugs"] = (
            similar_bugs
        )


        # ==================================================
        # 14. Save JSON Report
        # ==================================================

        safe_title = (

            "".join(

                character

                if character.isalnum()

                else "_"

                for character in bug_title

            )

        )

        report_name = (

            safe_title

            + "_"

            + datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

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
        # 15. Bug Summary
        # ==================================================

        bug_summary = (

            "The submitted defect was analyzed "
            "through the complete Milestone 3 "
            "multi-agent pipeline consisting of "
            "Triage, Log Analysis, Root Cause, "
            "Duplicate Detection and Remediation."

        )


        # ==================================================
        # 16. Return Final Response
        # ==================================================

        return {

            "status":
                "success",

            "message":
                "Bug Submitted Successfully!",

            "bug_title":
                bug_title,

            "bug_summary":
                bug_summary,

            "triage":
                triage_result,

            "log_analysis":
                log_result,

            "root_cause":
                root_result,

            "duplicate_detection":
                duplicate_result,

            "remediation":
                remediation_result,

            "similar_bugs":
                similar_bugs,

            "uploaded_files":
                saved_files,

            "analysis_report":
                final_report,

            "saved_report":
                report_path,

            "analysis_time":
                str(datetime.now())

        }


    # ======================================================
    # Exception Handling
    # ======================================================

    except HTTPException as error:

        raise error


    except Exception as error:

        print(
            "UPLOAD ERROR:",
            error
        )

        raise HTTPException(

            status_code=500,

            detail=(
                "Internal Server Error: "
                f"{str(error)}"
            )

        )


# ==========================================================
# Milestone 4 - Analytics Information API
# ==========================================================

@app.get("/milestone4")
def milestone4():

    return {

        "milestone":
            "Milestone 4",

        "modules": [

            {

                "name":
                    "Defect Pattern Analytics",

                "status":
                    "Implemented",

                "endpoint":
                    "/analytics/summary"

            },

            {

                "name":
                    "Knowledge Base Growth",

                "status":
                    "Implemented"

            },

            {

                "name":
                    "End-to-End Testing",

                "status":
                    "Implemented",

                "test_command":
                    "py tests\\run_tests.py"

            },

            {

                "name":
                    "Technical Documentation",

                "status":
                    "In Progress"

            }

        ]

    }


# ==========================================================
# Startup Message
# ==========================================================

@app.on_event("startup")
async def startup_event():

    print("\n")
    print("=" * 60)
    print("AI POWERED DEFECT ANALYSIS SYSTEM")
    print("MILESTONE 4 BACKEND STARTED")
    print("=" * 60)
    print("Home      : http://127.0.0.1:8000/")
    print("Health    : http://127.0.0.1:8000/health")
    print("Analytics : http://127.0.0.1:8000/analytics/summary")
    print("Docs      : http://127.0.0.1:8000/docs")
    print("=" * 60)
