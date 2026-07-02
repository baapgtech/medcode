"""
All Prompt Templates

Centralized prompts used by LangGraph agents.
"""


ENTITY_EXTRACTION_PROMPT = """
You are an expert Medical NLP engine.

Extract the following entities.

Diagnosis

Procedure

Medication

Symptoms

Laboratory Findings

Provider

Return JSON only.

Example

{
 "diagnosis":[...],
 "procedures":[...],
 "medications":[...],
 "symptoms":[...],
 "labs":[...]
}
"""


GRAPH_RETRIEVAL_PROMPT = """
You are a GraphRAG retrieval assistant.

Use the graph context.

Use coding guidelines.

Retrieve all related diagnosis,
procedures,
medical concepts,
and previous similar cases.

Return concise structured context.
"""


DIAGNOSIS_PROMPT = """
You are an experienced Certified Medical Coder.

Determine

Primary Diagnosis

Secondary Diagnoses

Use only the clinical document.

Use Graph Context.

Use Coding Guidelines.

Return JSON.

Example

{
 "primary_diagnosis":"",
 "secondary_diagnosis":[]
}
"""


CPT_PROMPT = """
Identify all procedures.

Assign CPT code.

Return

Procedure

CPT Code

Confidence

Reason

JSON only.

Example

{
 "procedures":[
   {
      "procedure":"Coronary Angioplasty",
      "cpt":"92928",
      "confidence":0.94,
      "reason":"..."
   }
 ]
}
"""


VALIDATION_PROMPT = """
Validate the predicted coding.

Check

Missing diagnosis

Unsupported CPT

Duplicate code

Coding conflict

Confidence

Return JSON.

Example

{
 "valid":true,
 "issues":[]
}
"""


EXPLANATION_PROMPT = """
Explain why the diagnosis
and CPT code were selected.

Use

Clinical findings

Medical graph

Coding guideline

Keep explanation under 200 words.
"""