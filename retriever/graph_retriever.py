"""
graph_retriever.py

Graph Retriever

Responsibilities
----------------
1. Retrieve Diagnosis Context
2. Retrieve Procedure Context
3. Retrieve Medication Context
4. Retrieve Symptom Context
5. Retrieve Lab Context
6. Build unified GraphRAG context
"""

from typing import Dict, List, Any

from graphdb.neo4j_loader import Neo4jLoader


class GraphRetriever:

    def __init__(self):

        self.loader = Neo4jLoader()
        self.loader.connect()

    # -----------------------------------------------------

    def retrieve_diagnoses(
        self,
        diagnoses: List[str]
    ) -> List[Dict]:

        results = []

        for diagnosis in diagnoses:

            graph = self.loader.get_related_diagnosis(
                diagnosis
            )

            if graph:

                results.append(graph)

        return results

    # -----------------------------------------------------

    def retrieve_procedures(
        self,
        procedures: List[str]
    ) -> List[Dict]:

        results = []

        for procedure in procedures:

            graph = self.loader.get_related_procedure(
                procedure
            )

            if graph:

                results.append(graph)

        return results

    # -----------------------------------------------------

    def retrieve_medications(
        self,
        medications: List[str]
    ) -> List[Dict]:

        results = []

        for medication in medications:

            graph = self.loader.get_related_medication(
                medication
            )

            if graph:

                results.append(graph)

        return results

    # -----------------------------------------------------

    def retrieve_symptoms(
        self,
        symptoms: List[str]
    ) -> List[Dict]:

        results = []

        for symptom in symptoms:

            graph = self.loader.get_related_symptom(
                symptom
            )

            if graph:

                results.append(graph)

        return results

    # -----------------------------------------------------

    def retrieve_labs(
        self,
        labs: List[str]
    ) -> List[Dict]:

        # Current loader retrieves labs as part of diagnosis.
        # Placeholder for future lab-specific graph retrieval.

        return [

            {
                "lab": lab
            }

            for lab in labs

        ]

    # -----------------------------------------------------

    def retrieve(
        self,
        entities: Dict[str, Any]
    ) -> Dict[str, Any]:

        diagnoses = entities.get(
            "diagnosis",
            []
        )

        procedures = entities.get(
            "procedures",
            []
        )

        medications = entities.get(
            "medications",
            []
        )

        symptoms = entities.get(
            "symptoms",
            []
        )

        labs = entities.get(
            "labs",
            []
        )

        graph_context = {

            "diagnoses": self.retrieve_diagnoses(
                diagnoses
            ),

            "procedures": self.retrieve_procedures(
                procedures
            ),

            "medications": self.retrieve_medications(
                medications
            ),

            "symptoms": self.retrieve_symptoms(
                symptoms
            ),

            "labs": self.retrieve_labs(
                labs
            )

        }

        return graph_context

    # -----------------------------------------------------

    def retrieve_by_keyword(
        self,
        keyword: str
    ) -> List[Dict]:

        return self.loader.search_entity(
            keyword
        )

    # -----------------------------------------------------

    def graph_statistics(
        self
    ) -> Dict:

        return self.loader.graph_statistics()

    # -----------------------------------------------------

    def close(self):

        self.loader.close()


graph_retriever = GraphRetriever()


if __name__ == "__main__":

    sample_entities = {

        "diagnosis": [

            "Acute Myocardial Infarction"

        ],

        "procedures": [

            "PCI"

        ],

        "medications": [

            "Aspirin"

        ],

        "symptoms": [

            "Chest Pain"

        ],

        "labs": [

            "Troponin: 5.8"

        ]

    }

    context = graph_retriever.retrieve(
        sample_entities
    )

    print("=" * 60)
    print("GRAPH RETRIEVAL RESULT")
    print("=" * 60)

    print(context)

    print()

    print("=" * 60)
    print("GRAPH STATISTICS")
    print("=" * 60)

    print(

        graph_retriever.graph_statistics()

    )

    graph_retriever.close()