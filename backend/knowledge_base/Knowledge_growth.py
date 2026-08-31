# ==========================================================
# Knowledge Base Growth Mechanism
# AI Powered Defect Analysis System
# Milestone 4
# ==========================================================

import chromadb
from sentence_transformers import SentenceTransformer
from datetime import datetime


class KnowledgeBaseGrowth:

    def __init__(self, database_path="../chroma_db"):

        print("Initializing Knowledge Base Growth...")

        # --------------------------------------------------
        # Load embedding model
        # --------------------------------------------------

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        # --------------------------------------------------
        # Connect to ChromaDB
        # --------------------------------------------------

        self.client = chromadb.PersistentClient(
            path=database_path
        )

        # --------------------------------------------------
        # Get existing collection
        # --------------------------------------------------

        try:

            self.collection = self.client.get_collection(
                "bug_reports"
            )

        except Exception:

            self.collection = self.client.create_collection(
                "bug_reports"
            )

        print("Knowledge Base Connected Successfully")

    # ======================================================
    # Add Verified Resolved Bug
    # ======================================================

    def add_resolved_bug(
        self,
        bug_id,
        bug_title,
        bug_description,
        root_cause,
        resolution,
        component="General",
        severity="Medium"
    ):

        # --------------------------------------------------
        # Combine information
        # --------------------------------------------------

        document = f"""
Bug ID: {bug_id}

Bug Title:
{bug_title}

Bug Description:
{bug_description}

Affected Component:
{component}

Severity:
{severity}

Root Cause:
{root_cause}

Verified Resolution:
{resolution}
"""

        # --------------------------------------------------
        # Generate embedding
        # --------------------------------------------------

        embedding = self.model.encode(
            document
        ).tolist()

        # --------------------------------------------------
        # Store in ChromaDB
        # --------------------------------------------------

        self.collection.add(

            ids=[str(bug_id)],

            documents=[document],

            embeddings=[embedding],

            metadatas=[{

                "bug_id": str(bug_id),

                "bug_title": bug_title,

                "component": component,

                "severity": severity,

                "root_cause": root_cause,

                "resolution": resolution,

                "status": "verified_resolved",

                "added_at": str(
                    datetime.now()
                )

            }]

        )

        return {

            "status": "success",

            "message":
                "Verified resolved bug added to knowledge base.",

            "bug_id": bug_id,

            "bug_title": bug_title,

            "status_type":
                "verified_resolved"

        }

    # ======================================================
    # Search Knowledge Base
    # ======================================================

    def search_similar_bugs(
        self,
        query,
        number_of_results=5
    ):

        # --------------------------------------------------
        # Create query embedding
        # --------------------------------------------------

        query_embedding = self.model.encode(
            query
        ).tolist()

        # --------------------------------------------------
        # Search ChromaDB
        # --------------------------------------------------

        results = self.collection.query(

            query_embeddings=[query_embedding],

            n_results=number_of_results

        )

        documents = (
            results.get("documents", [[]])[0]
        )

        distances = (
            results.get("distances", [[]])[0]
        )

        matches = []

        # --------------------------------------------------
        # Convert distance to similarity
        # --------------------------------------------------

        for document, distance in zip(
            documents,
            distances
        ):

            similarity = round(
                (1 - distance) * 100,
                2
            )

            # Keep value between 0 and 100

            similarity = max(
                0,
                min(100, similarity)
            )

            matches.append({

                "similarity":
                    similarity,

                "document":
                    document

            })

        return matches

    # ======================================================
    # Count Knowledge Base Entries
    # ======================================================

    def get_knowledge_base_count(self):

        try:

            count = self.collection.count()

            return {

                "total_entries":
                    count,

                "status":
                    "Knowledge Base Active"

            }

        except Exception as e:

            return {

                "total_entries":
                    0,

                "status":
                    f"Error: {str(e)}"

            }


# ==========================================================
# Test Knowledge Base Growth
# ==========================================================

if __name__ == "__main__":

    knowledge_base = KnowledgeBaseGrowth()

    print("\n==========================================")
    print("KNOWLEDGE BASE GROWTH TEST")
    print("==========================================")

    # ------------------------------------------------------
    # Add a verified resolved bug
    # ------------------------------------------------------

    result = knowledge_base.add_resolved_bug(

        bug_id="M4-TEST-001",

        bug_title=
            "Application Crashes After Login",

        bug_description=
            (
                "Application crashes after successful "
                "login because session initialization fails."
            ),

        root_cause=
            (
                "Session object was not initialized "
                "before login processing."
            ),

        resolution=
            (
                "Initialize the session object before "
                "processing the login request and add "
                "null validation."
            ),

        component=
            "Authentication Module",

        severity=
            "Critical"

    )

    print("\nAdded Bug:")

    print(result)

    # ------------------------------------------------------
    # Display Knowledge Base Count
    # ------------------------------------------------------

    count = knowledge_base.get_knowledge_base_count()

    print("\nKnowledge Base:")

    print(count)