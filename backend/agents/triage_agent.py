# ==========================================================
# Triage Agent
# AI Powered Defect Analysis System
# ==========================================================

class TriageAgent:

    def __init__(self):
        print("Triage Agent Initialized")

    def analyze(self, bug_title, bug_description):

        text = (bug_title + " " + bug_description).lower()

        severity = "Low"
        priority = "Low"
        component = "General"
        confidence = "80%"
        reasoning = "General software issue."

        # ==========================================
        # Authentication Issues
        # ==========================================

        if any(keyword in text for keyword in [
            "login",
            "authentication",
            "session",
            "credential",
            "password",
            "signin"
        ]):

            severity = "Critical"
            priority = "High"
            component = "Authentication Module"
            confidence = "98%"
            reasoning = (
                "The issue affects user authentication "
                "and prevents users from accessing the application."
            )

        # ==========================================
        # Database Issues
        # ==========================================

        elif any(keyword in text for keyword in [
            "database",
            "sql",
            "connection",
            "timeout",
            "mysql",
            "postgres"
        ]):

            severity = "High"
            priority = "High"
            component = "Database Module"
            confidence = "96%"
            reasoning = (
                "Database connectivity or query execution "
                "is affecting system functionality."
            )

        # ==========================================
        # API Issues
        # ==========================================

        elif any(keyword in text for keyword in [
            "api",
            "endpoint",
            "server",
            "request",
            "response"
        ]):

            severity = "Medium"
            priority = "Medium"
            component = "API Module"
            confidence = "93%"
            reasoning = (
                "The issue is related to API communication "
                "or server response."
            )

        # ==========================================
        # File Upload Issues
        # ==========================================

        elif any(keyword in text for keyword in [
            "upload",
            "file",
            "document",
            "attachment"
        ]):

            severity = "Medium"
            priority = "Medium"
            component = "File Management Module"
            confidence = "92%"
            reasoning = (
                "The problem affects document upload "
                "or file management functionality."
            )

        # ==========================================
        # UI Issues
        # ==========================================

        elif any(keyword in text for keyword in [
            "button",
            "page",
            "screen",
            "layout",
            "display",
            "ui"
        ]):

            severity = "Low"
            priority = "Low"
            component = "User Interface"
            confidence = "90%"
            reasoning = (
                "The issue impacts the user interface "
                "without affecting core functionality."
            )

        # ==========================================
        # Return Structured Output
        # ==========================================

        return {

            "severity": severity,

            "priority": priority,

            "affected_component": component,

            "confidence": confidence,

            "reasoning": reasoning

        }


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    agent = TriageAgent()

    result = agent.analyze(

        "Application Crashes After Login",

        "The application crashes immediately after user login due to session initialization failure."

    )

    print("\n===== TRIAGE AGENT OUTPUT =====")

    for key, value in result.items():

        print(f"{key} : {value}")