"""
graph_state.py

Shared state for Medical Coding Agentic GraphRAG pipeline.
"""

from typing import TypedDict, List, Dict, Any, Optional


class GraphState(TypedDict, total=False):

    # =====================================================
    # INPUT
    # =====================================================

    file_path: Optional[str]
    raw_document: Optional[str]
    document: str  # unified internal field (IMPORTANT)

    cleaned_document: str
    chunks: List[str]

    # =====================================================
    # NLP OUTPUT
    # =====================================================

    entities: Dict[str, Any]

    diagnosis_entities: List[str]
    procedure_entities: List[str]
    medication_entities: List[str]
    symptom_entities: List[str]
    lab_entities: List[str]

    # =====================================================
    # GRAPH
    # =====================================================

    graph_context: Dict[str, Any]
    vector_context: List[Dict[str, Any]]
    hybrid_context: Dict[str, Any]

    # =====================================================
    # MEDICAL CODING
    # =====================================================

    primary_diagnosis: Any  # dict or str
    secondary_diagnoses: List[Any]

    principal_diagnosis: Optional[str]

    diagnosis_codes: List[Dict[str, str]]
    cpt_codes: List[Dict[str, Any]]
    procedure_codes: List[Dict[str, str]]
    modifiers: List[str]

    # =====================================================
    # VALIDATION
    # =====================================================

    validation_score: float
    validation_errors: List[str]
    warnings: List[str]

    # =====================================================
    # FINAL OUTPUT
    # =====================================================

    explanation: str
    final_result: Dict[str, Any]

    # =====================================================
    # EXECUTION METADATA
    # =====================================================

    current_agent: str
    completed_agents: List[str]

    execution_time: float
    status: str
    error_message: Optional[str]


# ---------------------------------------------------------
# INITIAL STATE (FIXED FOR STREAMLIT + CLI)
# ---------------------------------------------------------

def create_initial_state(file_path: str = None, raw_document: str = None) -> GraphState:

    return {
        # INPUT
        "file_path": file_path,
        "raw_document": raw_document,
        "document": raw_document or "",

        "cleaned_document": "",
        "chunks": [],

        # NLP OUTPUT
        "entities": {},

        "diagnosis_entities": [],
        "procedure_entities": [],
        "medication_entities": [],
        "symptom_entities": [],
        "lab_entities": [],

        # GRAPH
        "graph_context": {},
        "vector_context": [],
        "hybrid_context": {},

        # MEDICAL CODING
        "primary_diagnosis": None,
        "secondary_diagnoses": [],
        "principal_diagnosis": None,

        "diagnosis_codes": [],
        "cpt_codes": [],
        "procedure_codes": [],
        "modifiers": [],

        # VALIDATION
        "validation_score": 0.0,
        "validation_errors": [],
        "warnings": [],

        # OUTPUT
        "explanation": "",
        "final_result": {},

        # EXECUTION
        "current_agent": "upload_agent",
        "completed_agents": [],
        "execution_time": 0.0,
        "status": "STARTED",
        "error_message": None
    }