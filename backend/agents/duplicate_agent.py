# ==========================================================
# Duplicate Detection Agent
# Milestone 3
# AI Powered Defect Analysis System
# ==========================================================


class DuplicateDetectionAgent:

    def __init__(self):

        print("=" * 60)
        print("Duplicate Detection Agent Initialized")
        print("=" * 60)

    # ======================================================
    # Detect Duplicate Bugs
    # ======================================================

    def detect_duplicates(self, similar_bugs):

        duplicate_matches = []

        # ----------------------------------------------
        # If ChromaDB returned similar bugs
        # ----------------------------------------------

        if similar_bugs:

            for bug in similar_bugs:

                similarity = bug.get("similarity", 0)
                title = bug.get("bug", "Unknown Bug")

                # Prototype historical resolution
                if "Authentication" in title:
                    resolution = (
                        "Initialized authentication session "
                        "before validating user credentials."
                    )

                elif "Login" in title:
                    resolution = (
                        "Handled NullPointerException and "
                        "improved login validation."
                    )

                elif "Database" in title:
                    resolution = (
                        "Optimized database connection pooling "
                        "and retry mechanism."
                    )

                elif "Session" in title:
                    resolution = (
                        "Created session object before use and "
                        "added session timeout handling."
                    )

                else:
                    resolution = (
                        "Applied exception handling and fixed "
                        "module configuration."
                    )

                duplicate_matches.append({

                    "bug_title": title,

                    "similarity_score": f"{round(similarity,2)}%",

                    "resolution_summary": resolution

                })

        # ----------------------------------------------
        # If no similar bugs found
        # ----------------------------------------------

        else:

            duplicate_matches.append({

                "bug_title": "No Similar Historical Bug Found",

                "similarity_score": "0%",

                "resolution_summary":
                "No previous resolved issue available."

            })

        # Sort by highest similarity

        duplicate_matches = sorted(

            duplicate_matches,

            key=lambda x: float(
                x["similarity_score"].replace("%", "")
            ),

            reverse=True

        )

        return {

            "duplicate_bug_count": len(duplicate_matches),

            "duplicate_matches": duplicate_matches

        }


# ==========================================================
# Testing
# ==========================================================

if __name__ == "__main__":

    sample_bugs = [

        {

            "similarity": 96.8,

            "bug": "Authentication Failure"

        },

        {

            "similarity": 94.5,

            "bug": "Login Crash"

        },

        {

            "similarity": 91.2,

            "bug": "Database Timeout"

        },

        {

            "similarity": 89.6,

            "bug": "Session Initialization Error"

        }

    ]

    agent = DuplicateDetectionAgent()

    result = agent.detect_duplicates(sample_bugs)

    print(result)