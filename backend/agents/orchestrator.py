# ==========================================================
# Multi-Agent Orchestrator
# AI Powered Defect Analysis System
# Milestone 3
# ==========================================================

from agents.triage_agent import TriageAgent
from agents.log_analysis_agent import LogAnalysisAgent
from agents.root_cause_agent import RootCauseAgent
from agents.duplicate_agent import DuplicateDetectionAgent
from agents.remediation_agent import RemediationAgent


class MultiAgentOrchestrator:

    def __init__(self):

        print("=" * 60)
        print("Initializing Multi-Agent Orchestrator...")
        print("=" * 60)

        self.triage_agent = TriageAgent()

        self.log_agent = LogAnalysisAgent()

        self.root_cause_agent = RootCauseAgent()

        self.duplicate_agent = DuplicateDetectionAgent()

        self.remediation_agent = RemediationAgent()

        print("=" * 60)
        print("All AI Agents Initialized Successfully")
        print("=" * 60)

    # ======================================================
    # Execute Complete AI Pipeline
    # ======================================================

    def analyze_bug(

        self,

        bug_title,

        bug_description,

        log_text,

        stack_trace,

        similar_bugs

    ):

        # --------------------------------------------------
        # Step 1 : Triage Analysis
        # --------------------------------------------------

        triage_result = self.triage_agent.analyze(

            bug_title,

            bug_description

        )

        # --------------------------------------------------
        # Step 2 : Log Analysis
        # --------------------------------------------------

        log_result = self.log_agent.analyze(

            log_text,

            stack_trace

        )

        # --------------------------------------------------
        # Step 3 : Root Cause Analysis
        # --------------------------------------------------

        root_result = self.root_cause_agent.analyze(

            bug_description,

            log_result,

            similar_bugs

        )

        # --------------------------------------------------
        # Step 4 : Duplicate Detection
        # --------------------------------------------------

        duplicate_result = self.duplicate_agent.detect_duplicates(

            similar_bugs

        )

        # --------------------------------------------------
        # Step 5 : AI Remediation
        # --------------------------------------------------

        remediation_result = self.remediation_agent.generate_remediation(

            root_result["root_cause"],

            duplicate_result["duplicate_matches"]

        )

        # --------------------------------------------------
        # Final Combined Report
        # --------------------------------------------------

        return {

            "triage": triage_result,

            "log_analysis": log_result,

            "root_cause": root_result,

            "duplicate_detection": duplicate_result,

            "remediation": remediation_result

        }


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    orchestrator = MultiAgentOrchestrator()

    bug_title = "Application Crashes After Login"

    bug_description = (
        "The application crashes immediately after login "
        "due to session initialization failure."
    )

    log_text = """
    ERROR Authentication Failed
    ERROR Database Connection Timeout
    """

    stack_trace = """
    Exception in thread "main"

    java.lang.NullPointerException

    at LoginController.login(LoginController.java:45)

    at LoginService.authenticate(LoginService.java:73)
    """

    similar_bugs = [

        {

            "similarity": 96.8,

            "bug": "Authentication Failure"

        },

        {

            "similarity": 94.5,

            "bug": "Login Crash"

        },

        {

            "similarity": 91.3,

            "bug": "Session Initialization Error"

        }

    ]

    result = orchestrator.analyze_bug(

        bug_title,

        bug_description,

        log_text,

        stack_trace,

        similar_bugs

    )

    print("\n================ FINAL AI REPORT ================\n")

    from pprint import pprint

    pprint(result)