import streamlit as st

from ai.rag_engine import (
    ask_rag_question,
    ingest_documents
)

def show():

    st.title("🤖 Placement RAG Chatbot")

    # Session state
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Build knowledge base
    if st.button("Ingest Knowledge Base"):

        with st.spinner(
            "Reading PDFs and building knowledge base..."
        ):

            result = ingest_documents()

        if result["status"] == "success":

            st.success(result["message"])

            st.write(
                f"Documents: {result['documents']}"
            )

            st.write(
                f"Chunks: {result['chunks']}"
            )

        else:

            st.warning(result["message"])

    # User question
    question = st.text_input(
        "Ask your placement question"
    )

    # Ask AI
    if st.button("Ask AI"):

        if question.strip() != "":

            with st.spinner(
                "Searching knowledge base..."
            ):

                result = ask_rag_question(question)

            answer = result["answer"]

            # Save chat history
            st.session_state.chat_history.append(
                ("User", question)
            )

            st.session_state.chat_history.append(
                ("AI", answer)
            )

        else:

            st.warning(
                "Please enter a question first."
            )

    # Display chat history
    if st.session_state.chat_history:

        st.write("### Chat History")

        for role, message in st.session_state.chat_history:

            st.write(
                f"**{role}:** {message}"
            )