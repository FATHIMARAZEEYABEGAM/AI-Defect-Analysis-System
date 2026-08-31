# ==========================================================
# Defect Pattern Analytics API
# AI Powered Defect Analysis System
# Milestone 4
# ==========================================================

from fastapi import APIRouter
import json
import os
from collections import Counter

# ==========================================================
# Router
# ==========================================================

router = APIRouter(
    prefix="/analytics",
    tags=["Defect Pattern Analytics"]
)

# ==========================================================
# Locations
# ==========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

REPORT_FOLDER = os.path.join(
    BASE_DIR,
    "reports"
)


# ==========================================================
# Read Saved Reports
# ==========================================================

def load_reports():

    reports = []

    if not os.path.exists(REPORT_FOLDER):
        return reports

    for filename in os.listdir(REPORT_FOLDER):

        if not filename.endswith(".json"):
            continue

        file_path = os.path.join(
            REPORT_FOLDER,
            filename
        )

        try:

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

                reports.append(data)

        except Exception as error:

            print(
                f"Could not read {filename}: {error}"
            )

    return reports


# ==========================================================
# Analytics API
# ==========================================================

@router.get("/summary")
def analytics_summary():

    reports = load_reports()

    severity_counter = Counter()
    component_counter = Counter()
    exception_counter = Counter()
    root_cause_counter = Counter()

    total_bugs = 0

    # ======================================================
    # Analyze Every Report
    # ======================================================

    for report in reports:

        total_bugs += 1

        # --------------------------------------------------
        # Triage
        # --------------------------------------------------

        triage = report.get(
            "triage",
            {}
        )

        severity = triage.get(
            "severity"
        )

        component = triage.get(
            "affected_component"
        )

        if severity:
            severity_counter[severity] += 1

        if component:
            component_counter[component] += 1

        # --------------------------------------------------
        # Log Analysis
        # --------------------------------------------------

        log_analysis = report.get(
            "log_analysis",
            {}
        )

        exception = log_analysis.get(
            "exception_type"
        )

        if exception:
            exception_counter[exception] += 1

        # --------------------------------------------------
        # Root Cause
        # --------------------------------------------------

        root_cause = report.get(
            "root_cause",
            {}
        )

        cause = root_cause.get(
            "root_cause"
        )

        if cause:
            root_cause_counter[cause] += 1

    # ======================================================
    # Return Analytics
    # ======================================================

    return {

        "status": "success",

        "total_bugs": total_bugs,

        "severity_distribution":
            dict(severity_counter),

        "affected_components":
            dict(component_counter),

        "exception_distribution":
            dict(exception_counter),

        "root_cause_patterns":
            dict(root_cause_counter)

    }


# ==========================================================
# Frequent Components
# ==========================================================

@router.get("/components")
def frequent_components():

    reports = load_reports()

    counter = Counter()

    for report in reports:

        triage = report.get(
            "triage",
            {}
        )

        component = triage.get(
            "affected_component"
        )

        if component:

            counter[component] += 1

    return {

        "status": "success",

        "components": [

            {
                "component": component,
                "count": count
            }

            for component, count
            in counter.most_common()

        ]

    }


# ==========================================================
# Severity Trends
# ==========================================================

@router.get("/severity")
def severity_analysis():

    reports = load_reports()

    counter = Counter()

    for report in reports:

        triage = report.get(
            "triage",
            {}
        )

        severity = triage.get(
            "severity"
        )

        if severity:

            counter[severity] += 1

    return {

        "status": "success",

        "severity": [

            {
                "severity": severity,
                "count": count
            }

            for severity, count
            in counter.items()

        ]

    }


# ==========================================================
# Root Cause Patterns
# ==========================================================

@router.get("/root-causes")
def root_cause_analysis():

    reports = load_reports()

    counter = Counter()

    for report in reports:

        root_data = report.get(
            "root_cause",
            {}
        )

        root_cause = root_data.get(
            "root_cause"
        )

        if root_cause:

            counter[root_cause] += 1

    return {

        "status": "success",

        "root_causes": [

            {
                "root_cause": cause,
                "count": count
            }

            for cause, count
            in counter.most_common()

        ]

    }


# ==========================================================
# Health Check
# ==========================================================

@router.get("/health")
def analytics_health():

    return {

        "status": "Analytics Module Running",

        "report_folder":
            REPORT_FOLDER

    }