# ==========================================================
# Defect Pattern Analytics Module
# AI Powered Defect Analysis System
# Milestone 4
# ==========================================================

import os
import json
from collections import Counter


class DefectAnalytics:

    def __init__(self, reports_folder="../reports"):
        self.reports_folder = reports_folder

        print("Defect Pattern Analytics Initialized")

    # ======================================================
    # Load JSON Reports
    # ======================================================

    def load_reports(self):

        reports = []

        if not os.path.exists(self.reports_folder):
            return reports

        for filename in os.listdir(self.reports_folder):

            if not filename.endswith(".json"):
                continue

            file_path = os.path.join(
                self.reports_folder,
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

            except Exception as e:

                print(
                    f"Could not read {filename}: {e}"
                )

        return reports

    # ======================================================
    # Helper Function
    # ======================================================

    def get_value(self, data, *keys):

        current = data

        for key in keys:

            if not isinstance(current, dict):
                return "Unknown"

            current = current.get(key)

            if current is None:
                return "Unknown"

        return current

    # ======================================================
    # Analyze Defect Patterns
    # ======================================================

    def analyze_patterns(self):

        reports = self.load_reports()

        # --------------------------------------------------
        # Default result
        # --------------------------------------------------

        if not reports:

            return {

                "total_bugs": 0,

                "severity_distribution": {},

                "priority_distribution": {},

                "affected_components": {},

                "root_causes": {},

                "exception_types": {},

                "summary": "No defect reports available."

            }

        # --------------------------------------------------
        # Counters
        # --------------------------------------------------

        severity_counter = Counter()

        priority_counter = Counter()

        component_counter = Counter()

        root_cause_counter = Counter()

        exception_counter = Counter()

        # --------------------------------------------------
        # Process Reports
        # --------------------------------------------------

        for report in reports:

            # ==================================================
            # Triage Data
            # ==================================================

            triage = report.get(
                "triage",
                {}
            )

            severity = triage.get(
                "severity",
                "Unknown"
            )

            priority = triage.get(
                "priority",
                "Unknown"
            )

            component = triage.get(
                "affected_component",
                "Unknown"
            )

            severity_counter[severity] += 1

            priority_counter[priority] += 1

            component_counter[component] += 1

            # ==================================================
            # Log Analysis Data
            # ==================================================

            log_analysis = report.get(
                "log_analysis",
                {}
            )

            exception_type = log_analysis.get(
                "exception_type",
                "Unknown"
            )

            exception_counter[exception_type] += 1

            # ==================================================
            # Root Cause Data
            # ==================================================

            root_cause_data = report.get(
                "root_cause",
                {}
            )

            root_cause = root_cause_data.get(
                "root_cause",
                "Unknown"
            )

            if isinstance(root_cause, list):

                for cause in root_cause:

                    root_cause_counter[
                        str(cause)
                    ] += 1

            else:

                root_cause_counter[
                    str(root_cause)
                ] += 1

        # ======================================================
        # Most Common Values
        # ======================================================

        most_common_component = (

            component_counter.most_common(1)[0][0]

            if component_counter

            else "Unknown"

        )

        most_common_severity = (

            severity_counter.most_common(1)[0][0]

            if severity_counter

            else "Unknown"

        )

        most_common_root_cause = (

            root_cause_counter.most_common(1)[0][0]

            if root_cause_counter

            else "Unknown"

        )

        # ======================================================
        # Return Analytics
        # ======================================================

        return {

            "total_bugs": len(reports),

            "severity_distribution":
                dict(severity_counter),

            "priority_distribution":
                dict(priority_counter),

            "affected_components":
                dict(component_counter),

            "root_causes":
                dict(root_cause_counter),

            "exception_types":
                dict(exception_counter),

            "most_common_component":
                most_common_component,

            "most_common_severity":
                most_common_severity,

            "most_common_root_cause":
                most_common_root_cause,

            "summary":
                (
                    f"{len(reports)} defect reports analyzed. "
                    f"Most affected component: "
                    f"{most_common_component}. "
                    f"Most common severity: "
                    f"{most_common_severity}."
                )

        }


# ==========================================================
# Test the Analytics Module
# ==========================================================

if __name__ == "__main__":

    analytics = DefectAnalytics()

    result = analytics.analyze_patterns()

    print("\n==========================================")
    print("DEFECT PATTERN ANALYTICS")
    print("==========================================")

    print(
        "\nTotal Bugs:",
        result["total_bugs"]
    )

    print(
        "\nSeverity Distribution:"
    )

    for key, value in result[
        "severity_distribution"
    ].items():

        print(
            f"{key}: {value}"
        )

    print(
        "\nAffected Components:"
    )

    for key, value in result[
        "affected_components"
    ].items():

        print(
            f"{key}: {value}"
        )

    print(
        "\nMost Common Component:",
        result["most_common_component"]
    )

    print(
        "\nMost Common Severity:",
        result["most_common_severity"]
    )

    print(
        "\nMost Common Root Cause:",
        result["most_common_root_cause"]
    )

    print(
        "\nSummary:",
        result["summary"]
    )