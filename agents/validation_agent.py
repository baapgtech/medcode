"""
validation_agent.py

Medical Coding Validation Agent

Responsibilities
----------------
1. Validate ICD coding
2. Validate CPT coding
3. Detect missing codes
4. Detect unknown mappings
5. Generate validation report
6. Calculate quality score
"""

from typing import Dict, Any


class ValidationAgent:

    def __init__(self):

        self.minimum_confidence = 0.80

    # -----------------------------------------------------

    def validate_primary(self, state):

        issues = []

        primary = state.get("primary_diagnosis")

        if primary is None:

            issues.append(
                "Primary diagnosis missing."
            )

            return issues

        if primary.get("diagnosis") is None:

            issues.append(
                "Primary diagnosis empty."
            )

        if primary.get("icd10") in [

            "",

            None,

            "UNKNOWN"

        ]:

            issues.append(
                "Primary ICD10 missing."
            )

        return issues

    # -----------------------------------------------------

    def validate_secondary(self, state):

        issues = []

        secondary = state.get(
            "secondary_diagnosis",
            []
        )

        for diagnosis in secondary:

            if diagnosis["icd10"] == "UNKNOWN":

                issues.append(

                    f"Unknown ICD code for "

                    f"{diagnosis['diagnosis']}"

                )

        return issues

    # -----------------------------------------------------

    def validate_cpt(self, state):

        issues = []

        codes = state.get(
            "cpt_codes",
            []
        )

        if len(codes) == 0:

            issues.append(
                "No CPT code generated."
            )

        for item in codes:

            if item["cpt_code"] == "UNKNOWN":

                issues.append(

                    f"Unknown CPT for "

                    f"{item['procedure']}"

                )

        return issues

    # -----------------------------------------------------

    def calculate_score(self, issues):

        score = 100

        score -= len(issues) * 10

        if score < 0:

            score = 0

        return score

    # -----------------------------------------------------

    def __call__(self, state: Dict[str, Any]):

        issues = []

        issues.extend(

            self.validate_primary(
                state
            )

        )

        issues.extend(

            self.validate_secondary(
                state
            )

        )

        issues.extend(

            self.validate_cpt(
                state
            )

        )

        quality = self.calculate_score(
            issues
        )

        passed = len(issues) == 0

        validation = {

            "passed": passed,

            "quality_score": quality,

            "issue_count": len(issues),

            "issues": issues

        }

        state["validation"] = validation

        print()

        print("=" * 60)

        print("Validation Agent")

        print("=" * 60)

        print()

        print("Validation Passed :", passed)

        print()

        print("Quality Score :", quality)

        print()

        if len(issues):

            print("Issues")

            for issue in issues:

                print("-", issue)

        else:

            print("No validation issues found.")

        return state


validation_agent = ValidationAgent()