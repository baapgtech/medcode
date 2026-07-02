import streamlit as st
from graphs.coding_graph import build_graph

st.set_page_config(page_title="Medical Coding GraphRAG", layout="wide")

st.title("🏥 Medical Coding Agentic GraphRAG")

uploaded_file = st.file_uploader("Upload Clinical Document", type=["txt", "pdf", "docx"])

if uploaded_file is not None:

    file_content = uploaded_file.read().decode("utf-8", errors="ignore")

    state = {
        "raw_document": file_content
    }

    graph = build_graph()

    with st.spinner("Processing Medical Document..."):

        result = graph.invoke(state)

    st.success("Processing Complete")

    st.subheader("Primary Diagnosis")
    st.write(result.get("primary_diagnosis"))

    st.subheader("Secondary Diagnoses")
    st.write(result.get("secondary_diagnoses"))

    st.subheader("Procedures")
    st.write(result.get("cpt_codes"))

    st.subheader("Graph Context")
    st.json(result.get("graph_context"))

    st.subheader("Explanation")
    st.write(result.get("explanation"))