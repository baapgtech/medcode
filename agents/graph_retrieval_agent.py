"""
graph_retrieval_agent.py

Graph Retrieval Agent

Responsibilities
----------------
1. Retrieve related graph context from Neo4j
2. Fetch diagnosis relationships
3. Fetch procedure relationships
4. Fetch medications
5. Fetch symptoms
6. Update LangGraph state
"""

from typing import Dict, Any

from graphdb.neo4j_loader import Neo4jLoader


class GraphRetrievalAgent:

    def __init__(self):

        self.loader = Neo4jLoader()

        try:
            self.loader.connect()
        except Exception as e:
            print(f"Neo4j connection failed: {e}")

    # --------------------------------------------------

    def retrieve_graph_context(self, entities: dict):

        graph_context = {

            "diagnoses": [],

            "procedures": [],

            "medications": [],

            "symptoms": []

        }

        # -------------------------
        # Diagnosis
        # -------------------------

        for diagnosis in entities.get("diagnosis", []):

            result = self.loader.get_related_diagnosis(
                diagnosis
            )

            graph_context["diagnoses"].append(result)

        # -------------------------
        # Procedure
        # -------------------------

        for procedure in entities.get("procedures", []):

            result = self.loader.get_related_procedure(
                procedure
            )

            graph_context["procedures"].append(result)

        # -------------------------
        # Medication
        # -------------------------

        for medication in entities.get("medications", []):

            result = self.loader.get_related_medication(
                medication
            )

            graph_context["medications"].append(result)

        # -------------------------
        # Symptoms
        # -------------------------

        for symptom in entities.get("symptoms", []):

            result = self.loader.get_related_symptom(
                symptom
            )

            graph_context["symptoms"].append(result)

        return graph_context

    # --------------------------------------------------

    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:

        entities = state.get("entities")

        if entities is None:

            raise ValueError(
                "Entity information missing."
            )

        graph_context = self.retrieve_graph_context(
            entities
        )

        state["graph_context"] = graph_context

        print()

        print("=" * 60)

        print("Graph Retrieval Agent")

        print("=" * 60)

        print("Retrieved Graph Context")

        print(graph_context)

        return state


graph_retrieval_agent = GraphRetrievalAgent()