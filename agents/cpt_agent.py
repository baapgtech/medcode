"""
cpt_agent.py

CPT Coding Agent

Responsibilities
----------------
1. Identify procedures
2. Assign CPT codes
3. Generate confidence score
4. Generate reasoning
5. Update LangGraph state
"""

from typing import Dict, Any, List


class CPTAgent:

    def __init__(self):

        # ------------------------------------------------------------------
        # Sample CPT Mapping
        # Replace with AMA CPT dataset or hospital mapping later.
        # ------------------------------------------------------------------

        self.cpt_mapping = {

            "Coronary Angiography": {
                "code": "93454",
                "description": "Coronary angiography"
            },

            "PCI": {
                "code": "92928",
                "description": "Percutaneous coronary intervention"
            },

            "Angioplasty": {
                "code": "92920",
                "description": "Percutaneous transluminal coronary angioplasty"
            },

            "Appendectomy": {
                "code": "44950",
                "description": "Appendectomy"
            },

            "Colonoscopy": {
                "code": "45378",
                "description": "Diagnostic colonoscopy"
            },

            "CT Scan": {
                "code": "71260",
                "description": "CT Chest with contrast"
            },

            "MRI": {
                "code": "70553",
                "description": "MRI Brain"
            },

            "ECG": {
                "code": "93000",
                "description": "Electrocardiogram"
            },

            "Echocardiogram": {
                "code": "93306",
                "description": "Complete Echocardiogram"
            },

            "X-Ray": {
                "code": "71046",
                "description": "Chest X-Ray"
            }

        }

    # ----------------------------------------------------------

    def get_confidence(self, procedure: str):

        if procedure in self.cpt_mapping:
            return 0.95

        return 0.50

    # ----------------------------------------------------------

    def generate_reason(self, procedure: str):

        if procedure in self.cpt_mapping:

            return (
                f"CPT selected because the clinical "
                f"document contains procedure '{procedure}'."
            )

        return "No matching CPT code found."

    # ----------------------------------------------------------

    def assign_codes(
        self,
        procedures: List[str]
    ):

        results = []

        for procedure in procedures:

            if procedure in self.cpt_mapping:

                info = self.cpt_mapping[procedure]

                results.append({

                    "procedure": procedure,

                    "cpt_code": info["code"],

                    "description": info["description"],

                    "confidence": self.get_confidence(
                        procedure
                    ),

                    "reason": self.generate_reason(
                        procedure
                    )

                })

            else:

                results.append({

                    "procedure": procedure,

                    "cpt_code": "UNKNOWN",

                    "description": "Unknown Procedure",

                    "confidence": 0.40,

                    "reason": "Procedure not present in CPT mapping."

                })

        return results

    # ----------------------------------------------------------

    def __call__(self, state: Dict[str, Any]):

        entities = state.get(
            "entities",
            {}
        )

        procedures = entities.get(
            "procedures",
            []
        )

        cpt_codes = self.assign_codes(
            procedures
        )

        state["procedures"] = procedures

        state["cpt_codes"] = cpt_codes

        print()

        print("=" * 60)

        print("CPT Coding Agent")

        print("=" * 60)

        for item in cpt_codes:

            print()

            print("Procedure :", item["procedure"])

            print("CPT Code  :", item["cpt_code"])

            print("Confidence:", item["confidence"])

        return state


cpt_agent = CPTAgent()