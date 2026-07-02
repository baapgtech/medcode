"""
graph_schema.py

Neo4j Graph Schema (Improved for GraphRAG)

Improvements:
- Neo4j 5 compatible constraints
- Added FULLTEXT indexes for better retrieval
- Better drop schema logging
- Clean structure for production POC
"""

from typing import List


# =====================================================
# SCHEMA DEFINITIONS
# =====================================================

SCHEMA_QUERIES: List[str] = [

    # -----------------------------------------------------
    # CONSTRAINTS (Uniqueness)
    # -----------------------------------------------------

    """
    CREATE CONSTRAINT diagnosis_name IF NOT EXISTS
    FOR (d:Diagnosis)
    REQUIRE d.name IS UNIQUE
    """,

    """
    CREATE CONSTRAINT procedure_name IF NOT EXISTS
    FOR (p:Procedure)
    REQUIRE p.name IS UNIQUE
    """,

    """
    CREATE CONSTRAINT medication_name IF NOT EXISTS
    FOR (m:Medication)
    REQUIRE m.name IS UNIQUE
    """,

    """
    CREATE CONSTRAINT symptom_name IF NOT EXISTS
    FOR (s:Symptom)
    REQUIRE s.name IS UNIQUE
    """,

    """
    CREATE CONSTRAINT lab_name IF NOT EXISTS
    FOR (l:Lab)
    REQUIRE l.name IS UNIQUE
    """,

    # -----------------------------------------------------
    # INDEXES (Fast lookup)
    # -----------------------------------------------------

    """
    CREATE INDEX diagnosis_index IF NOT EXISTS
    FOR (d:Diagnosis)
    ON (d.name)
    """,

    """
    CREATE INDEX procedure_index IF NOT EXISTS
    FOR (p:Procedure)
    ON (p.name)
    """,

    """
    CREATE INDEX medication_index IF NOT EXISTS
    FOR (m:Medication)
    ON (m.name)
    """,

    """
    CREATE INDEX symptom_index IF NOT EXISTS
    FOR (s:Symptom)
    ON (s.name)
    """,

    """
    CREATE INDEX lab_index IF NOT EXISTS
    FOR (l:Lab)
    ON (l.name)
    """,

    # -----------------------------------------------------
    # FULL TEXT INDEX (VERY IMPORTANT for GraphRAG)
    # -----------------------------------------------------

    """
    CREATE FULLTEXT INDEX diagnosis_fulltext IF NOT EXISTS
    FOR (d:Diagnosis)
    ON EACH [d.name]
    """,

    """
    CREATE FULLTEXT INDEX procedure_fulltext IF NOT EXISTS
    FOR (p:Procedure)
    ON EACH [p.name]
    """,

    """
    CREATE FULLTEXT INDEX symptom_fulltext IF NOT EXISTS
    FOR (s:Symptom)
    ON EACH [s.name]
    """
]


# =====================================================
# GRAPH SCHEMA CLASS
# =====================================================

class GraphSchema:
    """
    Neo4j Graph Schema Manager
    """

    def __init__(self):
        self.schema_queries = SCHEMA_QUERIES

    def create_schema(self, driver):
        """
        Create constraints and indexes
        """

        with driver.session() as session:
            for query in self.schema_queries:
                session.run(query)

        print("=" * 60)
        print("Neo4j Schema Created Successfully")
        print("=" * 60)

    def drop_schema(self, driver):
        """
        Drop constraints and indexes safely
        """

        drop_queries = [

            "DROP CONSTRAINT diagnosis_name IF EXISTS",
            "DROP CONSTRAINT procedure_name IF EXISTS",
            "DROP CONSTRAINT medication_name IF EXISTS",
            "DROP CONSTRAINT symptom_name IF EXISTS",
            "DROP CONSTRAINT lab_name IF EXISTS",

            "DROP INDEX diagnosis_index IF EXISTS",
            "DROP INDEX procedure_index IF EXISTS",
            "DROP INDEX medication_index IF EXISTS",
            "DROP INDEX symptom_index IF EXISTS",
            "DROP INDEX lab_index IF EXISTS",

            "DROP INDEX diagnosis_fulltext IF EXISTS",
            "DROP INDEX procedure_fulltext IF EXISTS",
            "DROP INDEX symptom_fulltext IF EXISTS"

        ]

        with driver.session() as session:
            for query in drop_queries:
                try:
                    session.run(query)
                except Exception as e:
                    print(f"Drop warning: {str(e)}")

        print("=" * 60)
        print("Schema Dropped Successfully")
        print("=" * 60)