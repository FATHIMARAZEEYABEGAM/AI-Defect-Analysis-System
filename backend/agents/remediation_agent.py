# ==========================================================
# Remediation Agent
# Milestone 3
# AI Powered Defect Analysis System
# ==========================================================


class RemediationAgent:

    def __init__(self):

        print("=" * 60)
        print("Remediation Agent Initialized")
        print("=" * 60)

    # ======================================================
    # Generate AI Recommendations
    # ======================================================

    def generate_remediation(

        self,

        root_cause,

        duplicate_matches

    ):

        recommendations = []

        root = root_cause.lower()

        # ==============================================
        # Root Cause Based Recommendations
        # ==============================================

        if "nullpointerexception" in root:

            recommendations.extend([

                "Initialize all objects before use.",

                "Perform null checks before accessing objects.",

                "Add exception handling for NullPointerException."

            ])

        elif "database" in root:

            recommendations.extend([

                "Verify database connectivity.",

                "Enable connection pooling.",

                "Implement retry mechanism for failed connections."

            ])

        elif "authentication" in root:

            recommendations.extend([

                "Validate user credentials.",

                "Secure authentication tokens.",

                "Improve session validation."

            ])

        elif "session" in root:

            recommendations.extend([

                "Initialize session object correctly.",

                "Handle expired sessions.",

                "Improve session lifecycle management."

            ])

        else:

            recommendations.extend([

                "Review application logs carefully.",

                "Improve exception handling.",

                "Follow coding best practices."

            ])

        # ==============================================
        # Historical Resolution Suggestions
        # ==============================================

        if duplicate_matches:

            for bug in duplicate_matches[:3]:

                recommendations.append(

                    f'Historical Fix: {bug["resolution_summary"]}'

                )

        # ==============================================
        # Engineering Best Practices
        # ==============================================

        recommendations.extend([

            "Add detailed application logging.",

            "Write unit tests for affected module.",

            "Perform regression testing before deployment.",

            "Review the affected code with peer developers.",

            "Monitor the application after applying the fix."

        ])

        # ==============================================
        # Remove Duplicate Suggestions
        # ==============================================

        final_recommendations = []

        for item in recommendations:

            if item not in final_recommendations:

                final_recommendations.append(item)

        # ==============================================
        # Return Report
        # ==============================================

        return {

            "recommendation_count":

                len(final_recommendations),

            "recommendations":

                final_recommendations

        }


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    root = "NullPointerException occurred because session object was not initialized."

    duplicates = [

        {

            "bug_title": "Authentication Failure",

            "similarity_score": "96%",

            "resolution_summary":

                "Initialized authentication session before login."

        },

        {

            "bug_title": "Login Crash",

            "similarity_score": "94%",

            "resolution_summary":

                "Handled NullPointerException safely."

        }

    ]

    agent = RemediationAgent()

    result = agent.generate_remediation(

        root,

        duplicates

    )

    print(result)