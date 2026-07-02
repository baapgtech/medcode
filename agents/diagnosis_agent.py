"""
diagnosis_agent.py

Diagnosis Coding Agent

Responsibilities
----------------
1. Select Primary Diagnosis
2. Select Secondary Diagnoses
3. Map Diagnosis -> ICD10 Code
4. Calculate confidence score
5. Update LangGraph state
"""

from typing import Dict, Any


class DiagnosisAgent:

    def __init__(self):

        # Sample ICD Mapping
        # Later load from CSV or Neo4j

        self.icd_map = {

            "Acute Myocardial Infarction": "I21.9",

            "Type 2 Diabetes": "E11.9",

            "Diabetes Mellitus": "E11.9",

            "Hypertension": "I10",

            "Acute Kidney Injury": "N17.9",

            "Pneumonia": "J18.9",

            "Heart Failure": "I50.9",

            "Stroke": "I63.9",

            "Asthma": "J45.909",

            "Covid-19": "U07.1"

        }

    # ---------------------------------------------------

    def select_primary(self, diagnoses):

        if len(diagnoses) == 0:
            return None

        priority = [

            "Acute Myocardial Infarction",

            "Stroke",

            "Acute Kidney Injury",

            "Heart Failure",

            "Pneumonia"

        ]

        for disease in priority:

            if disease in diagnoses:
                return disease

        return diagnoses[0]

    # ---------------------------------------------------

    def select_secondary(self, diagnoses, primary):

        secondary = []

        for diagnosis in diagnoses:

            if diagnosis != primary:

                secondary.append(diagnosis)

        return secondary

    # ---------------------------------------------------

    def map_icd(self, diagnosis):

        return self.icd_map.get(
            diagnosis,
            "UNKNOWN"
        )

    # ---------------------------------------------------

    def confidence(self, diagnoses):

        if len(diagnoses) == 0:
            return 0.0

        score = 0.75

        if len(diagnoses) > 1:
            score += 0.10

        if len(diagnoses) > 2:
            score += 0.10

        if score > 0.95:
            score = 0.95

        return round(score, 2)

    # ---------------------------------------------------

    def __call__(self, state: Dict[str, Any]):

        entities = state.get("entities", {})

        diagnoses = entities.get(
            "diagnosis",
            []
        )

        primary = self.select_primary(
            diagnoses
        )

        secondary = self.select_secondary(
            diagnoses,
            primary
        )

        primary_code = self.map_icd(
            primary
        ) if primary else ""

        secondary_codes = []

        for diagnosis in secondary:

            secondary_codes.append({

                "diagnosis": diagnosis,

                "icd10": self.map_icd(diagnosis)

            })

        confidence = self.confidence(
            diagnoses
        )

        state["primary_diagnosis"] = {

            "diagnosis": primary,

            "icd10": primary_code

        }

        state["secondary_diagnosis"] = secondary_codes

        state["confidence"] = confidence

        print()

        print("=" * 60)

        print("Diagnosis Agent")

        print("=" * 60)

        print("Primary Diagnosis")

        print(state["primary_diagnosis"])

        print()

        print("Secondary Diagnosis")

        print(state["secondary_diagnosis"])

        print()

        print("Confidence")

        print(confidence)

        return state


diagnosis_agent = DiagnosisAgent()