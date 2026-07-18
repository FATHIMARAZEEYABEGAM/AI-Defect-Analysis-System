# ==========================================================
# Log Analysis Agent
# AI Powered Defect Analysis System
# ==========================================================

import re


class LogAnalysisAgent:

    def __init__(self):
        print("Log Analysis Agent Initialized")

    def analyze(self, log_text, stack_trace):

        # Default values
        exception_type = "Unknown Exception"
        failure_point = "Unknown"
        affected_code_path = "Unknown Module"
        error_category = "General Error"
        confidence = "80%"
        reasoning = "No specific error pattern detected."

        combined_text = (log_text + "\n" + stack_trace).lower()

        # ==================================================
        # NullPointerException
        # ==================================================

        if "nullpointerexception" in combined_text:

            exception_type = "NullPointerException"
            failure_point = "LoginController.java"
            affected_code_path = "Authentication Module"
            error_category = "Runtime Exception"
            confidence = "98%"
            reasoning = (
                "A null object reference was accessed during "
                "the login process."
            )

        # ==================================================
        # Database Timeout
        # ==================================================

        elif "database" in combined_text or "timeout" in combined_text:

            exception_type = "DatabaseTimeoutException"
            failure_point = "DatabaseService.java"
            affected_code_path = "Database Module"
            error_category = "Database Error"
            confidence = "96%"
            reasoning = (
                "The database did not respond within the expected time."
            )

        # ==================================================
        # Authentication Failure
        # ==================================================

        elif "authentication" in combined_text:

            exception_type = "AuthenticationException"
            failure_point = "AuthenticationService.java"
            affected_code_path = "Authentication Module"
            error_category = "Security Error"
            confidence = "95%"
            reasoning = (
                "User authentication failed due to invalid credentials "
                "or authentication service issues."
            )

        # ==================================================
        # File Upload Error
        # ==================================================

        elif "upload" in combined_text:

            exception_type = "FileUploadException"
            failure_point = "UploadController.java"
            affected_code_path = "File Management Module"
            error_category = "File Error"
            confidence = "93%"
            reasoning = (
                "The uploaded file could not be processed successfully."
            )

        # ==================================================
        # API Error
        # ==================================================

        elif "api" in combined_text:

            exception_type = "APIException"
            failure_point = "ApiService.java"
            affected_code_path = "API Module"
            error_category = "Communication Error"
            confidence = "92%"
            reasoning = (
                "The API request failed due to server communication issues."
            )

        # ==================================================
        # Try to extract Java file from stack trace
        # ==================================================

        java_file = re.search(r'([A-Za-z0-9_]+\.java)', stack_trace)

        if java_file:
            failure_point = java_file.group(1)

        # ==================================================
        # Return Structured Output
        # ==================================================

        return {

            "exception_type": exception_type,

            "failure_point": failure_point,

            "affected_code_path": affected_code_path,

            "error_category": error_category,

            "confidence": confidence,

            "reasoning": reasoning

        }


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    agent = LogAnalysisAgent()

    sample_log = """
    ERROR Authentication Failed
    ERROR Database Connection Timeout
    """

    sample_stack = """
    Exception in thread "main"

    java.lang.NullPointerException

    at LoginController.login(LoginController.java:45)

    at LoginService.authenticate(LoginService.java:73)

    at Main.main(Main.java:22)
    """

    result = agent.analyze(sample_log, sample_stack)

    print("\n===== LOG ANALYSIS OUTPUT =====")

    for key, value in result.items():

        print(f"{key} : {value}")