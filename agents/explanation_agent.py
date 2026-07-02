"""
explanation_agent.py

Explanation Agent

Responsibilities
----------------
1. Generate coding explanation
2. Summarize ICD selection
3. Summarize CPT selection
4. Include GraphRAG evidence
5. Include validation summary
6. Update LangGraph state
"""

from typing import Dict, Any


class ExplanationAgent:

    def build_explanation(self, state: Dict[str, Any]) -> str:

        primary = state.get("primary_diagnosis", {})
        secondary = state.get("secondary_diagnosis", [])
        cpt_codes = state.get("cpt_codes", [])
        entities = state.get("entities", {})
        validation = state.get("validation", {})
        graph_context = state.get("graph_context", {})
        confidence = state.get("confidence", 0)

        explanation = []

        explanation.append("=" * 60)
        explanation.append("MEDICAL CODING EXPLANATION")
        explanation.append("=" * 60)
        explanation.append("")

        # -----------------------------------------------------
        # Primary Diagnosis
        # -----------------------------------------------------

        explanation.append("Primary Diagnosis")
        explanation.append("------------------------------")

        if primary:

            explanation.append(
                f"Diagnosis : {primary.get('diagnosis')}"
            )

            explanation.append(
                f"ICD-10    : {primary.get('icd10')}"
            )

        else:

            explanation.append("No primary diagnosis identified.")

        explanation.append("")

        # -----------------------------------------------------
        # Secondary Diagnosis
        # -----------------------------------------------------

        explanation.append("Secondary Diagnoses")
        explanation.append("------------------------------")

        if secondary:

            for item in secondary:

                explanation.append(
                    f"{item['diagnosis']} ({item['icd10']})"
                )

        else:

            explanation.append("None")

        explanation.append("")

        # -----------------------------------------------------
        # CPT
        # -----------------------------------------------------

        explanation.append("Procedures / CPT")
        explanation.append("------------------------------")

        if cpt_codes:

            for item in cpt_codes:

                explanation.append(

                    f"{item['procedure']}"

                    f" -> "

                    f"{item['cpt_code']}"

                )

        else:

            explanation.append("No CPT code assigned.")

        explanation.append("")

        # -----------------------------------------------------
        # Clinical Evidence
        # -----------------------------------------------------

        explanation.append("Clinical Evidence")
        explanation.append("------------------------------")

        for key, values in entities.items():

            if values:

                explanation.append(

                    f"{key.title()} : "

                    f"{', '.join(values)}"

                )

        explanation.append("")

        # -----------------------------------------------------
        # GraphRAG Evidence
        # -----------------------------------------------------

        explanation.append("GraphRAG Context")
        explanation.append("------------------------------")

        if graph_context:

            explanation.append(str(graph_context))

        else:

            explanation.append(
                "No graph context available."
            )

        explanation.append("")

        # -----------------------------------------------------
        # Validation
        # -----------------------------------------------------

        explanation.append("Validation")
        explanation.append("------------------------------")

        explanation.append(

            f"Passed : "

            f"{validation.get('passed')}"

        )

        explanation.append(

            f"Quality Score : "

            f"{validation.get('quality_score')}"

        )

        issues = validation.get("issues", [])

        if issues:

            explanation.append("Issues:")

            for issue in issues:

                explanation.append(

                    f"- {issue}"

                )

        else:

            explanation.append(

                "No validation issues."

            )

        explanation.append("")

        # -----------------------------------------------------
        # Confidence
        # -----------------------------------------------------

        explanation.append("Overall Confidence")
        explanation.append("------------------------------")

        explanation.append(

            f"{confidence}"

        )

        explanation.append("")

        explanation.append(
            "This coding recommendation "
            "was generated using extracted "
            "clinical entities, GraphRAG "
            "context, ICD mapping, CPT mapping "
            "and validation rules."
        )

        return "\n".join(explanation)

    # ---------------------------------------------------------

    def __call__(self, state: Dict[str, Any]):

        explanation = self.build_explanation(state)

        state["explanation"] = explanation

        print()

        print(explanation)

        return state


explanation_agent = ExplanationAgent()