"""
graph_queries.py

Centralized Cypher Queries for Medical Coding GraphRAG
"""

# =====================================================
# NODE CREATION
# =====================================================

CREATE_DIAGNOSIS = """
MERGE (d:Diagnosis {name:$name})
RETURN d
"""

CREATE_PROCEDURE = """
MERGE (p:Procedure {name:$name})
RETURN p
"""

CREATE_MEDICATION = """
MERGE (m:Medication {name:$name})
RETURN m
"""

CREATE_SYMPTOM = """
MERGE (s:Symptom {name:$name})
RETURN s
"""

CREATE_LAB = """
MERGE (l:Lab {name:$name})
RETURN l
"""

# =====================================================
# RELATIONSHIPS (STANDARDIZED)
# =====================================================

# Diagnosis → Procedure
LINK_DIAGNOSIS_PROCEDURE = """
MATCH (d:Diagnosis {name:$diagnosis})
MATCH (p:Procedure {name:$procedure})
MERGE (d)-[:HAS_PROCEDURE]->(p)
RETURN d,p
"""

# Diagnosis → Medication (FIXED NAME)
LINK_DIAGNOSIS_MEDICATION = """
MATCH (d:Diagnosis {name:$diagnosis})
MATCH (m:Medication {name:$medication})
MERGE (d)-[:HAS_MEDICATION]->(m)
RETURN d,m
"""

# Diagnosis → Symptom
LINK_DIAGNOSIS_SYMPTOM = """
MATCH (d:Diagnosis {name:$diagnosis})
MATCH (s:Symptom {name:$symptom})
MERGE (d)-[:HAS_SYMPTOM]->(s)
RETURN d,s
"""

# Diagnosis → Lab
LINK_DIAGNOSIS_LAB = """
MATCH (d:Diagnosis {name:$diagnosis})
MATCH (l:Lab {name:$lab})
MERGE (d)-[:HAS_LAB]->(l)
RETURN d,l
"""

# =====================================================
# GRAPH RETRIEVAL (FIXED CONSISTENCY)
# =====================================================

GET_RELATED_DIAGNOSIS = """
MATCH (d:Diagnosis {name:$diagnosis})

OPTIONAL MATCH (d)-[:HAS_PROCEDURE]->(p)
OPTIONAL MATCH (d)-[:HAS_MEDICATION]->(m)
OPTIONAL MATCH (d)-[:HAS_SYMPTOM]->(s)
OPTIONAL MATCH (d)-[:HAS_LAB]->(l)

RETURN
    d.name AS diagnosis,
    collect(DISTINCT p.name) AS procedures,
    collect(DISTINCT m.name) AS medications,
    collect(DISTINCT s.name) AS symptoms,
    collect(DISTINCT l.name) AS labs
"""