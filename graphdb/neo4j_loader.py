"""
neo4j_loader.py

Neo4j Database Loader

Responsibilities
----------------
1. Connect to Neo4j
2. Create Schema
3. Create Medical Nodes
4. Create Relationships
5. Retrieve Graph Context
"""

from neo4j import GraphDatabase
from config.settings import settings
from graphdb.graph_schema import GraphSchema


class Neo4jLoader:

    def __init__(self):

        self.uri = settings.NEO4J_URI
        self.username = settings.NEO4J_USERNAME
        self.password = settings.NEO4J_PASSWORD

        self.driver = None

    # --------------------------------------------------

    def connect(self):

        if self.driver is None:

            self.driver = GraphDatabase.driver(
                self.uri,
                auth=(
                    self.username,
                    self.password
                )
            )

            print("Neo4j Connected")

        return self.driver

    # --------------------------------------------------

    def close(self):

        if self.driver:

            self.driver.close()

            self.driver = None

            print("Neo4j Connection Closed")

    # --------------------------------------------------

    def execute_query(
        self,
        query,
        parameters=None
    ):

        if self.driver is None:

            self.connect()

        with self.driver.session() as session:

            result = session.run(
                query,
                parameters or {}
            )

            return list(result)

    # --------------------------------------------------

    def create_schema(self):

        if self.driver is None:

            self.connect()

        schema = GraphSchema()

        schema.create_schema(
            self.driver
        )

    # --------------------------------------------------
    # Diagnosis
    # --------------------------------------------------

    def create_diagnosis(
        self,
        diagnosis
    ):

        query = """

        MERGE (d:Diagnosis
        {
            name:$name
        })

        """

        self.execute_query(

            query,

            {

                "name": diagnosis

            }

        )

    # --------------------------------------------------
    # Procedure
    # --------------------------------------------------

    def create_procedure(
        self,
        procedure
    ):

        query = """

        MERGE (p:Procedure
        {
            name:$name
        })

        """

        self.execute_query(

            query,

            {

                "name": procedure

            }

        )

    # --------------------------------------------------
    # Medication
    # --------------------------------------------------

    def create_medication(
        self,
        medication
    ):

        query = """

        MERGE (m:Medication
        {
            name:$name
        })

        """

        self.execute_query(

            query,

            {

                "name": medication

            }

        )

    # --------------------------------------------------
    # Symptom
    # --------------------------------------------------

    def create_symptom(
        self,
        symptom
    ):

        query = """

        MERGE (s:Symptom
        {
            name:$name
        })

        """

        self.execute_query(

            query,

            {

                "name": symptom

            }

        )

    # --------------------------------------------------
    # Laboratory
    # --------------------------------------------------

    def create_lab(
        self,
        lab
    ):

        query = """

        MERGE (l:Lab
        {
            name:$name
        })

        """

        self.execute_query(

            query,

            {

                "name": lab

            }

        )

    # --------------------------------------------------

    def clear_graph(self):

        query = """

        MATCH (n)

        DETACH DELETE n

        """

        self.execute_query(query)

        print("Graph Cleared")
    # --------------------------------------------------
    # Relationship Creation
    # --------------------------------------------------

    def link_diagnosis_procedure(self, diagnosis, procedure):

        query = """
        MATCH (d:Diagnosis {name:$diagnosis})
        MATCH (p:Procedure {name:$procedure})

        MERGE (d)-[:HAS_PROCEDURE]->(p)
        """

        self.execute_query(
            query,
            {
                "diagnosis": diagnosis,
                "procedure": procedure
            }
        )

    # --------------------------------------------------

    def link_diagnosis_medication(self, diagnosis, medication):

        query = """
        MATCH (d:Diagnosis {name:$diagnosis})
        MATCH (m:Medication {name:$medication})

        MERGE (d)-[:TREATED_WITH]->(m)
        """

        self.execute_query(
            query,
            {
                "diagnosis": diagnosis,
                "medication": medication
            }
        )

    # --------------------------------------------------

    def link_diagnosis_symptom(self, diagnosis, symptom):

        query = """
        MATCH (d:Diagnosis {name:$diagnosis})
        MATCH (s:Symptom {name:$symptom})

        MERGE (d)-[:HAS_SYMPTOM]->(s)
        """

        self.execute_query(
            query,
            {
                "diagnosis": diagnosis,
                "symptom": symptom
            }
        )

    # --------------------------------------------------

    def link_diagnosis_lab(self, diagnosis, lab):

        query = """
        MATCH (d:Diagnosis {name:$diagnosis})
        MATCH (l:Lab {name:$lab})

        MERGE (d)-[:HAS_LAB]->(l)
        """

        self.execute_query(
            query,
            {
                "diagnosis": diagnosis,
                "lab": lab
            }
        )

    # --------------------------------------------------
    # Graph Retrieval
    # --------------------------------------------------

    def get_related_diagnosis(self, diagnosis):

        query = """
        MATCH (d:Diagnosis {name:$diagnosis})

        OPTIONAL MATCH (d)-[:HAS_PROCEDURE]->(p:Procedure)
        OPTIONAL MATCH (d)-[:TREATED_WITH]->(m:Medication)
        OPTIONAL MATCH (d)-[:HAS_SYMPTOM]->(s:Symptom)
        OPTIONAL MATCH (d)-[:HAS_LAB]->(l:Lab)

        RETURN
            d.name AS diagnosis,
            collect(DISTINCT p.name) AS procedures,
            collect(DISTINCT m.name) AS medications,
            collect(DISTINCT s.name) AS symptoms,
            collect(DISTINCT l.name) AS labs
        """

        records = self.execute_query(
            query,
            {
                "diagnosis": diagnosis
            }
        )

        if not records:
            return {}

        record = records[0]

        return {
            "diagnosis": record["diagnosis"],
            "procedures": record["procedures"],
            "medications": record["medications"],
            "symptoms": record["symptoms"],
            "labs": record["labs"]
        }

    # --------------------------------------------------

    def get_related_procedure(self, procedure):

        query = """
        MATCH (p:Procedure {name:$procedure})

        OPTIONAL MATCH (d:Diagnosis)-[:HAS_PROCEDURE]->(p)

        RETURN
            p.name AS procedure,
            collect(DISTINCT d.name) AS diagnoses
        """

        records = self.execute_query(
            query,
            {
                "procedure": procedure
            }
        )

        if not records:
            return {}

        record = records[0]

        return {
            "procedure": record["procedure"],
            "diagnoses": record["diagnoses"]
        }

    # --------------------------------------------------

    def get_related_medication(self, medication):

        query = """
        MATCH (m:Medication {name:$medication})

        OPTIONAL MATCH (d:Diagnosis)-[:TREATED_WITH]->(m)

        RETURN
            m.name AS medication,
            collect(DISTINCT d.name) AS diagnoses
        """

        records = self.execute_query(
            query,
            {
                "medication": medication
            }
        )

        if not records:
            return {}

        record = records[0]

        return {
            "medication": record["medication"],
            "diagnoses": record["diagnoses"]
        }

    # --------------------------------------------------

    def get_related_symptom(self, symptom):

        query = """
        MATCH (s:Symptom {name:$symptom})

        OPTIONAL MATCH (d:Diagnosis)-[:HAS_SYMPTOM]->(s)

        RETURN
            s.name AS symptom,
            collect(DISTINCT d.name) AS diagnoses
        """

        records = self.execute_query(
            query,
            {
                "symptom": symptom
            }
        )

        if not records:
            return {}

        record = records[0]

        return {
            "symptom": record["symptom"],
            "diagnoses": record["diagnoses"]
        }

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    def search_entity(self, keyword):

        query = """
        MATCH (n)

        WHERE toLower(n.name)
        CONTAINS toLower($keyword)

        RETURN
            labels(n)[0] AS label,
            n.name AS name
        LIMIT 20
        """

        records = self.execute_query(
            query,
            {
                "keyword": keyword
            }
        )

        return [

            {
                "label": r["label"],
                "name": r["name"]
            }

            for r in records

        ]

    # --------------------------------------------------
    # Statistics
    # --------------------------------------------------

    def graph_statistics(self):

        query = """
        MATCH (n)

        RETURN
        labels(n)[0] AS label,
        count(*) AS total
        """

        records = self.execute_query(query)

        stats = {}

        for record in records:

            stats[record["label"]] = record["total"]

        return stats