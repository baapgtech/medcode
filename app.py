"""
Main Entry Point

Medical Coding GraphRAG
"""

from graphs.coding_graph import build_graph
from graphdb.neo4j_loader import Neo4jLoader
from config.settings import settings


def initialize():

    print("=" * 60)
    print("Medical Coding Agentic GraphRAG")
    print("=" * 60)

    loader = Neo4jLoader()

    loader.connect()

    loader.create_schema()

    print("Neo4j Connected")


def load_sample_document():

    return """
PATIENT NAME: John Doe

AGE: 62

Chief Complaint:
Chest pain and shortness of breath.

History:
Patient has hypertension and diabetes mellitus type 2.
Presented with severe chest pain.

Assessment:
Acute Myocardial Infarction.

Procedure:
Coronary angiography followed by percutaneous coronary intervention (PCI).

Discharge:
Stable.
"""


def print_result(result):

    print()

    print("=" * 70)

    print("FINAL MEDICAL CODING RESULT")

    print("=" * 70)

    print()

    print("Primary Diagnosis")

    print(result.get("primary_diagnosis"))

    print()

    print("Secondary Diagnoses")

    for d in result.get("secondary_diagnosis", []):

        print("-", d)

    print()

    print("Procedures")

    for p in result.get("procedures", []):

        print("-", p)

    print()

    print("CPT Codes")

    for c in result.get("cpt_codes", []):

        print("-", c)

    print()

    print("Confidence")

    print(result.get("confidence"))

    print()

    print("Explanation")

    print(result.get("explanation"))

    print("=" * 70)


def main():

    initialize()

    graph = build_graph()

    clinical_document = load_sample_document()

    initial_state = {

        "raw_document": clinical_document,

        "cleaned_document": "",

        "chunks": [],

        "entities": {},

        "diagnosis_entities": [],

        "procedure_entities": [],

        "medication_entities": [],

        "symptom_entities": [],

        "lab_entities": [],

        "graph_context": {},

        "vector_context": [],

        "hybrid_context": {},

        "primary_diagnosis": None,

        "secondary_diagnoses": [],

        "principal_diagnosis": None,

        "diagnosis_codes": [],

        "cpt_codes": [],

        "procedure_codes": [],

        "modifiers": [],

        "validation_score": 0.0,

        "validation_errors": [],

        "warnings": [],

        "explanation": "",

        "final_result": {},

        "current_agent": "preprocess",

        "completed_agents": [],

        "execution_time": 0.0,

        "status": "STARTED",

        "error_message": None

    }

    result = graph.invoke(initial_state)

    print(result)
if __name__ == "__main__":

    main()