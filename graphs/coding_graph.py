"""
coding_graph.py

Medical Coding Agentic GraphRAG

Version 1
Input = Clinical Text
(No PDF Upload)
"""

from langgraph.graph import StateGraph, END

from graphs.graph_state import GraphState

from agents.preprocess_agent import preprocess_agent
from agents.entity_agent import entity_agent
from agents.graph_builder_agent import graph_builder_agent
from agents.graph_retrieval_agent import graph_retrieval_agent
from agents.diagnosis_agent import diagnosis_agent
from agents.cpt_agent import cpt_agent
from agents.validation_agent import validation_agent
from agents.explanation_agent import explanation_agent


def build_graph():

    workflow = StateGraph(GraphState)

    # -------------------------------------------------
    # Register Nodes
    # -------------------------------------------------

    workflow.add_node(
        "preprocess",
        preprocess_agent
    )

    workflow.add_node(
        "entity",
        entity_agent
    )

    workflow.add_node(
        "graph_builder",
        graph_builder_agent
    )

    workflow.add_node(
        "graph_retrieval",
        graph_retrieval_agent
    )

    workflow.add_node(
        "diagnosis",
        diagnosis_agent
    )

    workflow.add_node(
        "cpt",
        cpt_agent
    )

    workflow.add_node(
        "validation",
        validation_agent
    )

    workflow.add_node(
        "explanation",
        explanation_agent
    )

    # -------------------------------------------------
    # Entry Point
    # -------------------------------------------------

    workflow.set_entry_point("preprocess")

    # -------------------------------------------------
    # Workflow
    # -------------------------------------------------

    workflow.add_edge(
        "preprocess",
        "entity"
    )

    workflow.add_edge(
        "entity",
        "graph_builder"
    )

    workflow.add_edge(
        "graph_builder",
        "graph_retrieval"
    )

    workflow.add_edge(
        "graph_retrieval",
        "diagnosis"
    )

    workflow.add_edge(
        "diagnosis",
        "cpt"
    )

    workflow.add_edge(
        "cpt",
        "validation"
    )

    workflow.add_edge(
        "validation",
        "explanation"
    )

    workflow.add_edge(
        "explanation",
        END
    )

    return workflow.compile()


if __name__ == "__main__":

    graph = build_graph()

    print("=" * 60)
    print("Medical Coding Graph")
    print("=" * 60)

    print(graph)