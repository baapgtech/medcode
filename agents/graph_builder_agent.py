"""
graph_builder_agent.py

Graph Builder Agent (Improved for GraphRAG)

Fixes:
- Normalization (case consistency)
- Deduplication
- Safe empty handling
- Better logging
- Stable Neo4j writes
"""

from typing import Dict, Any, List

from graphdb.neo4j_loader import Neo4jLoader


class GraphBuilderAgent:

    def __init__(self):
        self.loader = Neo4jLoader()

        try:
            self.loader.connect()
        except Exception as e:
            print(f"[WARNING] Neo4j connection failed: {e}")

    # =====================================================
    # HELPERS
    # =====================================================

    def _normalize(self, items: List[str]) -> List[str]:
        """
        Normalize and deduplicate entities
        """
        if not items:
            return []

        return list({
            item.strip().title()
            for item in items
            if item and item.strip()
        })

    # =====================================================
    # GRAPH BUILDER
    # =====================================================

    def build_graph(self, entities: dict):

        diagnosis = self._normalize(entities.get("diagnosis", []))
        procedures = self._normalize(entities.get("procedures", []))
        medications = self._normalize(entities.get("medications", []))
        symptoms = self._normalize(entities.get("symptoms", []))
        labs = self._normalize(entities.get("labs", []))

        # -------------------------
        # Node Creation
        # -------------------------

        for dx in diagnosis:
            self.loader.create_diagnosis(dx)

        for proc in procedures:
            self.loader.create_procedure(proc)

        for med in medications:
            self.loader.create_medication(med)

        for symptom in symptoms:
            self.loader.create_symptom(symptom)

        for lab in labs:
            self.loader.create_lab(lab)

        # -------------------------
        # Relationships
        # -------------------------

        for dx in diagnosis:

            for proc in procedures:
                self.loader.link_diagnosis_procedure(dx, proc)

            for med in medications:
                self.loader.link_diagnosis_medication(dx, med)

            for symptom in symptoms:
                self.loader.link_diagnosis_symptom(dx, symptom)

            for lab in labs:
                self.loader.link_diagnosis_lab(dx, lab)

        # -------------------------
        # Summary
        # -------------------------

        summary = {
            "diagnosis_count": len(diagnosis),
            "procedure_count": len(procedures),
            "medication_count": len(medications),
            "symptom_count": len(symptoms),
            "lab_count": len(labs)
        }

        return summary

    # =====================================================
    # LANGGRAPH NODE
    # =====================================================

    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:

        entities = state.get("entities")

        if not entities:
            raise ValueError("Entities not found in graph state.")

        summary = self.build_graph(entities)

        state["graph_context"] = summary

        print()
        print("=" * 60)
        print("Graph Builder Agent")
        print("=" * 60)
        print(summary)

        return state


graph_builder_agent = GraphBuilderAgent()