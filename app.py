import os
import streamlit as st
from src.analyzer import analyze_policy, compare_policies
from src.ingestion import ingest_pdfs

st.set_page_config(page_title="AI Policy Intelligence System")

st.title("AI Policy Intelligence System")

st.header("Upload Policies")

uploaded_files = st.file_uploader(
    "Upload PDF files",
    type="pdf",
    accept_multiple_files=True
)

if uploaded_files:
    os.makedirs("data/policies", exist_ok=True)

    for file in uploaded_files:
        with open(f"data/policies/{file.name}", "wb") as f:
            f.write(file.read())

    st.success("Files uploaded!")

    if st.button("Process Documents"):
        ingest_pdfs()
        st.success("Vector DB created!")

policy_files = os.listdir("data/policies") if os.path.exists("data/policies") else []

selected_policy = st.selectbox(
    "Select Policy (optional)",
    ["None"] + policy_files
)

query = st.text_input("Enter your question")

mode = st.selectbox(
    "Mode",
    ["Single Policy Analysis", "Multi Policy Comparison"]
)

if st.button("Run"):

    if not query:
        st.warning("Enter a question")
    else:
        if mode == "Multi Policy Comparison":
            result = compare_policies(query)
            st.subheader("Comparison")
            st.write(result)

        else:
            result, sources = analyze_policy(selected_policy, query)

            st.subheader("Answer")
            st.write(result)

            st.subheader("Sources (Highlighted)")
            for i, src in enumerate(sources):
                st.markdown(f"**{i+1}. {src['policy']}**")
                st.markdown(src["content"])