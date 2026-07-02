"""
hybrid_retriever.py

Hybrid Retrieval System for Medical Coding GraphRAG

Combines:
---------
1. Graph Retriever (Neo4j medical relationships)
2. Vector Retriever (ICD/CPT guideline similarity)

Output:
-------
Unified ranked evidence for coding agents
"""

from typing import Dict, Any, List

from retriever.graph_retriever import GraphRetriever
from retriever.vector_retriever import VectorRetriever


class HybridRetriever:

    def __init__(self):

        self.graph_retriever = GraphRetriever()

        self.vector_retriever = VectorRetriever()

    # -----------------------------------------------------

    def retrieve_graph_context(
        self,
        entities: Dict[str, Any]
    ) -> Dict[str, Any]:

        return self.graph_retriever.retrieve(entities)

    # -----------------------------------------------------

    def retrieve_vector_context(
        self,
        query: str,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:

        return self.vector_retriever.retrieve(
            query,
            top_k=top_k
        )

    # -----------------------------------------------------

    def merge_contexts(
        self,
        graph_context: Dict[str, Any],
        vector_context: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        """
        Merge graph + vector evidence into unified structure
        """

        merged = {

            "graph": graph_context,

            "vector": vector_context,

            "summary": {
                "graph_nodes": 0,
                "vector_chunks": len(vector_context)
            }
        }

        # Count graph nodes
        total_nodes = 0

        for key, value in graph_context.items():

            if isinstance(value, list):

                total_nodes += len(value)

        merged["summary"]["graph_nodes"] = total_nodes

        return merged

    # -----------------------------------------------------

    def rank_vector_results(
        self,
        vector_results: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:

        """
        Sort vector results by relevance score
        (lower L2 distance = better match)
        """

        return sorted(
            vector_results,
            key=lambda x: x.get("score", 999)
        )

    # -----------------------------------------------------

    def retrieve(
        self,
        entities: Dict[str, Any],
        query: str
    ) -> Dict[str, Any]:

        """
        Main hybrid retrieval function
        """

        # Step 1: Graph Context
        graph_context = self.retrieve_graph_context(
            entities
        )

        # Step 2: Vector Context
        vector_context = self.retrieve_vector_context(
            query
        )

        # Step 3: Rank vector results
        vector_context = self.rank_vector_results(
            vector_context
        )

        # Step 4: Merge both contexts
        hybrid_context = self.merge_contexts(
            graph_context,
            vector_context
        )

        return hybrid_context

    # -----------------------------------------------------

    def explain_retrieval(
        self,
        hybrid_context: Dict[str, Any]
    ) -> str:

        """
        Simple debug explanation of retrieval quality
        """

        graph_nodes = hybrid_context["summary"]["graph_nodes"]

        vector_chunks = hybrid_context["summary"]["vector_chunks"]

        return (

            f"Hybrid Retrieval Completed:\n"
            f"- Graph Nodes Retrieved: {graph_nodes}\n"
            f"- Vector Chunks Retrieved: {vector_chunks}\n"
        )

    # -----------------------------------------------------

    def close(self):

        self.graph_retriever.close()
        self.vector_retriever.clear()


# =========================================================
# Example Usage
# =========================================================

if __name__ == "__main__":

    retriever = HybridRetriever()

    sample_entities = {

        "diagnosis": [
            "Acute Myocardial Infarction"
        ],

        "procedures": [
            "PCI"
        ],

        "medications": [
            "Aspirin"
        ],

        "symptoms": [
            "Chest Pain"
        ],

        "labs": [
            "Troponin"
        ]

    }

    query = "ICD coding for myocardial infarction and PCI procedure"

    result = retriever.retrieve(
        sample_entities,
        query
    )

    print("=" * 60)
    print("HYBRID RETRIEVER OUTPUT")
    print("=" * 60)

    print(result)

    print()

    print(retriever.explain_retrieval(result))

    retriever.close()