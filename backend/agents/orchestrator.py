# ==========================================================
# Multi-Agent Orchestrator
# AI Powered Defect Analysis System
# ==========================================================

import json
import os
from datetime import datetime


class Orchestrator:

    def __init__(self):
        print("Multi-Agent Orchestrator Initialized")

        self.output_folder = "output"

        os.makedirs(self.output_folder, exist_ok=True)

    # ======================================================
    # Combine All Agent Outputs
    # ======================================================

    def combine(

        self,

        bug_title,

        bug_description,

        triage_result,

        log_result,

        similar_bugs

    ):

        report = {

            "bug_title": bug_title,

            "bug_description": bug_description,

            "generated_time": str(datetime.now()),

            "triage_agent": {

                "severity":
                    triage_result["severity"],

                "priority":
                    triage_result["priority"],

                "affected_component":
                    triage_result["affected_component"],

                "confidence":
                    triage_result["confidence"],

                "reasoning":
                    triage_result["reasoning"]

            },

            "log_analysis_agent": {

                "exception_type":
                    log_result["exception_type"],

                "failure_point":
                    log_result["failure_point"],

                "affected_code_path":
                    log_result["affected_code_path"],

                "error_category":
                    log_result["error_category"],

                "confidence":
                    log_result["confidence"],

                "reasoning":
                    log_result["reasoning"]

            },

            "similar_historical_bugs":

                similar_bugs

        }

        return report

    # ======================================================
    # Save JSON Report
    # ======================================================

    def save_report(self, report):

        filename = "analysis_report.json"

        filepath = os.path.join(

            self.output_folder,

            filename

        )

        with open(

            filepath,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                report,

                file,

                indent=4

            )

        print()

        print("Analysis Report Saved Successfully")

        print(filepath)

        return filepath


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    orchestrator = Orchestrator()

    triage_output = {

        "severity": "Critical",

        "priority": "High",

        "affected_component": "Authentication Module",

        "confidence": "98%",

        "reasoning":
        "Application crashes immediately after login."

    }

    log_output = {

        "exception_type":
        "NullPointerException",

        "failure_point":
        "LoginController.java",

        "affected_code_path":
        "Authentication Module",

        "error_category":
        "Runtime Exception",

        "confidence":
        "98%",

        "reasoning":
        "Null object reference accessed."

    }

    similar_bugs = [

        {

            "similarity": 96,

            "bug":
            "Authentication Failure"

        },

        {

            "similarity": 94,

            "bug":
            "Login Crash"

        },

        {

            "similarity": 91,

            "bug":
            "Session Initialization Error"

        }

    ]

    final_report = orchestrator.combine(

        bug_title="Application Crashes After Login",

        bug_description="Application crashes after successful login.",

        triage_result=triage_output,

        log_result=log_output,

        similar_bugs=similar_bugs

    )

    orchestrator.save_report(final_report)

    print()

    print("========== FINAL COMBINED REPORT ==========")

    print(json.dumps(final_report, indent=4))