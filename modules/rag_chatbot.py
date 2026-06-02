import streamlit as st

from ai.rag_engine import ask_rag_question, ingest_documents


def show():

    st.title("Placement Chatbot")

    if st.button("Ingest Knowledge Base"):

        with st.spinner("Reading PDFs and building knowledge base..."):
            result = ingest_documents()

        if result["status"] == "success":
            st.success(result["message"])
            st.write(f"Documents: {result['documents']}")
            st.write(f"Chunks: {result['chunks']}")
        else:
            st.warning(result["message"])

    question = st.text_input(
        "Ask a placement-related question"
    )

    if st.button("Ask"):

        if not question.strip():
            st.warning("Please enter a question first.")
            return

        with st.spinner("Searching knowledge base..."):
            result = ask_rag_question(question)

        st.write("### AI Response")
        st.info(result["answer"])

        if result["sources"]:
            st.subheader("Sources")
            for source in result["sources"]:
                st.write(f"- {source}")
