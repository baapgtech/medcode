"""
entity_agent.py

Medical Entity Extraction Agent (Improved)

Fixes:
- Consistent normalization
- Better lab extraction
- Deduplication
- Stable GraphRAG output
"""

import re
from typing import Dict, Any, List


class EntityAgent:

    def __init__(self):

        self.diagnosis_list = [
            "acute myocardial infarction",
            "myocardial infarction",
            "type 2 diabetes",
            "diabetes mellitus",
            "hypertension",
            "acute kidney injury",
            "pneumonia",
            "heart failure",
            "stroke",
            "covid-19",
            "asthma"
        ]

        self.procedure_list = [
            "coronary angiography",
            "angioplasty",
            "pci",
            "appendectomy",
            "colonoscopy",
            "ct scan",
            "mri",
            "x-ray",
            "ecg",
            "echocardiogram"
        ]

        self.medication_list = [
            "aspirin",
            "metformin",
            "atorvastatin",
            "clopidogrel",
            "amlodipine",
            "lisinopril",
            "insulin",
            "paracetamol"
        ]

        self.symptom_list = [
            "chest pain",
            "shortness of breath",
            "fever",
            "cough",
            "headache",
            "fatigue",
            "dizziness",
            "vomiting"
        ]

        self.lab_patterns = [
            r"troponin\s*[:\-]?\s*[\d\.]+",
            r"creatinine\s*[:\-]?\s*[\d\.]+",
            r"glucose\s*[:\-]?\s*[\d\.]+",
            r"hba1c\s*[:\-]?\s*[\d\.]+",
            r"hemoglobin\s*[:\-]?\s*[\d\.]+"
        ]

    # =====================================================
    # HELPERS
    # =====================================================

    def extract_dictionary(self, text: str, dictionary: List[str]) -> List[str]:

        results = []
        lower = text.lower()

        for item in dictionary:
            if item.lower() in lower:
                results.append(item.strip().title())

        return sorted(list(set(results)))

    def extract_labs(self, text: str) -> List[str]:

        labs = []

        for pattern in self.lab_patterns:
            matches = re.findall(pattern, text, flags=re.IGNORECASE)
            labs.extend(matches)

        return sorted(list(set(labs)))

    # =====================================================
    # MAIN NODE
    # =====================================================

    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:

        document = state.get("cleaned_document", "")

        if not document:
            raise ValueError(
                "cleaned_document not found in GraphState."
            )

        diagnoses = self.extract_dictionary(document, self.diagnosis_list)
        procedures = self.extract_dictionary(document, self.procedure_list)
        medications = self.extract_dictionary(document, self.medication_list)
        symptoms = self.extract_dictionary(document, self.symptom_list)
        labs = self.extract_labs(document)

        entities = {
            "diagnosis": diagnoses,
            "procedures": procedures,
            "medications": medications,
            "symptoms": symptoms,
            "labs": labs
        }

        # -----------------------------
        # Update full state
        # -----------------------------
        state["entities"] = entities

        state["diagnosis_entities"] = diagnoses
        state["procedure_entities"] = procedures
        state["medication_entities"] = medications
        state["symptom_entities"] = symptoms
        state["lab_entities"] = labs

        state["current_agent"] = "entity"

        state["completed_agents"] = state.get("completed_agents", []) + ["entity"]

        # -----------------------------
        # Logging
        # -----------------------------
        print()
        print("=" * 60)
        print("Entity Extraction Agent")
        print("=" * 60)

        print("Diagnoses :", diagnoses)
        print("Procedures:", procedures)
        print("Medications:", medications)
        print("Symptoms:", symptoms)
        print("Labs:", labs)

        return state


entity_agent = EntityAgent()