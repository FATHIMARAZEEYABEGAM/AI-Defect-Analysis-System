# ==========================================================
# End-to-End Testing Module
# AI Powered Defect Analysis System
# Milestone 4
# ==========================================================

import json
import os
import sys
from datetime import datetime

# ==========================================================
# Add backend folder to Python path
# ==========================================================

CURRENT_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

BACKEND_DIR = os.path.dirname(
    CURRENT_DIR
)

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

# ==========================================================
# Import Existing Agents
# ==========================================================

from agents.triage_agent import TriageAgent
from agents.log_analysis_agent import LogAnalysisAgent


# ==========================================================
# File Locations
# ==========================================================

TEST_CASE_FILE = os.path.join(
    CURRENT_DIR,
    "test_cases.json"
)

RESULT_FILE = os.path.join(
    CURRENT_DIR,
    "test_results.json"
)


# ==========================================================
# Initialize Agents
# ==========================================================

triage_agent = TriageAgent()

log_agent = LogAnalysisAgent()


# ==========================================================
# Load Test Cases
# ==========================================================

def load_test_cases():

    with open(
        TEST_CASE_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# ==========================================================
# Compare Expected and Actual Values
# ==========================================================

def check_accuracy(expected, actual):

    if str(expected).lower() == str(actual).lower():

        return True

    return False


# ==========================================================
# Run Individual Test
# ==========================================================

def run_test(test_case):

    test_id = test_case["test_id"]

    bug_title = test_case["bug_title"]

    bug_description = test_case["bug_description"]

    log_text = test_case["log_text"]

    stack_trace = test_case["stack_trace"]

    # ------------------------------------------------------
    # Run Triage Agent
    # ------------------------------------------------------

    triage_result = triage_agent.analyze(

        bug_title,

        bug_description

    )

    # ------------------------------------------------------
    # Run Log Analysis Agent
    # ------------------------------------------------------

    log_result = log_agent.analyze(

        log_text,

        stack_trace

    )

    # ------------------------------------------------------
    # Expected Values
    # ------------------------------------------------------

    expected_severity = test_case[
        "expected_severity"
    ]

    expected_component = test_case[
        "expected_component"
    ]

    expected_exception = test_case[
        "expected_exception"
    ]

    # ------------------------------------------------------
    # Actual Values
    # ------------------------------------------------------

    actual_severity = triage_result.get(
        "severity",
        "Unknown"
    )

    actual_component = triage_result.get(
        "affected_component",
        "Unknown"
    )

    actual_exception = log_result.get(
        "exception_type",
        "Unknown Exception"
    )

    # ------------------------------------------------------
    # Accuracy Checks
    # ------------------------------------------------------

    severity_correct = check_accuracy(
        expected_severity,
        actual_severity
    )

    component_correct = check_accuracy(
        expected_component,
        actual_component
    )

    exception_correct = check_accuracy(
        expected_exception,
        actual_exception
    )

    # ------------------------------------------------------
    # Calculate Test Accuracy
    # ------------------------------------------------------

    correct_predictions = sum([

        severity_correct,

        component_correct,

        exception_correct

    ])

    total_predictions = 3

    accuracy = round(

        (
            correct_predictions /
            total_predictions
        ) * 100,

        2

    )

    # ------------------------------------------------------
    # Test Status
    # ------------------------------------------------------

    if accuracy == 100:

        status = "PASS"

    elif accuracy >= 66.67:

        status = "PARTIAL"

    else:

        status = "FAIL"

    # ------------------------------------------------------
    # Return Result
    # ------------------------------------------------------

    return {

        "test_id": test_id,

        "bug_title": bug_title,

        "expected": {

            "severity":
                expected_severity,

            "component":
                expected_component,

            "exception":
                expected_exception

        },

        "actual": {

            "severity":
                actual_severity,

            "component":
                actual_component,

            "exception":
                actual_exception

        },

        "checks": {

            "severity":
                severity_correct,

            "component":
                component_correct,

            "exception":
                exception_correct

        },

        "accuracy":
            accuracy,

        "status":
            status

    }


# ==========================================================
# Run All Tests
# ==========================================================

def run_all_tests():

    test_cases = load_test_cases()

    results = []

    print("\n")
    print("=" * 65)
    print("AI DEFECT ANALYSIS SYSTEM")
    print("MILESTONE 4 - END-TO-END TESTING")
    print("=" * 65)

    print(
        f"\nTotal Test Cases: {len(test_cases)}"
    )

    # ------------------------------------------------------
    # Run Tests
    # ------------------------------------------------------

    for test_case in test_cases:

        print("\n" + "-" * 65)

        result = run_test(test_case)

        results.append(result)

        print(
            f"Test ID: {result['test_id']}"
        )

        print(
            f"Bug: {result['bug_title']}"
        )

        print(
            f"Expected Severity: "
            f"{result['expected']['severity']}"
        )

        print(
            f"Actual Severity: "
            f"{result['actual']['severity']}"
        )

        print(
            f"Expected Component: "
            f"{result['expected']['component']}"
        )

        print(
            f"Actual Component: "
            f"{result['actual']['component']}"
        )

        print(
            f"Expected Exception: "
            f"{result['expected']['exception']}"
        )

        print(
            f"Actual Exception: "
            f"{result['actual']['exception']}"
        )

        print(
            f"Accuracy: "
            f"{result['accuracy']}%"
        )

        print(
            f"Status: "
            f"{result['status']}"
        )

    # ======================================================
    # Overall Accuracy
    # ======================================================

    total_accuracy = sum(
        result["accuracy"]
        for result in results
    )

    if results:

        average_accuracy = round(

            total_accuracy /
            len(results),

            2

        )

    else:

        average_accuracy = 0

    # ======================================================
    # Pass Count
    # ======================================================

    passed = sum(

        1

        for result in results

        if result["status"] == "PASS"

    )

    partial = sum(

        1

        for result in results

        if result["status"] == "PARTIAL"

    )

    failed = sum(

        1

        for result in results

        if result["status"] == "FAIL"

    )

    # ======================================================
    # Final Report
    # ======================================================

    final_report = {

        "project":
            "AI Powered Defect Analysis System",

        "milestone":
            "Milestone 4",

        "testing_type":
            "End-to-End Testing",

        "test_date":
            str(datetime.now()),

        "total_test_cases":
            len(test_cases),

        "passed":
            passed,

        "partial":
            partial,

        "failed":
            failed,

        "average_accuracy":
            average_accuracy,

        "results":
            results

    }

    # ======================================================
    # Save Test Results
    # ======================================================

    with open(

        RESULT_FILE,

        "w",

        encoding="utf-8"

    ) as file:

        json.dump(

            final_report,

            file,

            indent=4

        )

    # ======================================================
    # Display Final Summary
    # ======================================================

    print("\n")
    print("=" * 65)
    print("FINAL TESTING SUMMARY")
    print("=" * 65)

    print(
        f"Total Tests : {len(test_cases)}"
    )

    print(
        f"Passed      : {passed}"
    )

    print(
        f"Partial     : {partial}"
    )

    print(
        f"Failed      : {failed}"
    )

    print(
        f"Average Accuracy : "
        f"{average_accuracy}%"
    )

    print(
        f"\nResults saved to:"
    )

    print(
        RESULT_FILE
    )

    print("=" * 65)


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    run_all_tests()