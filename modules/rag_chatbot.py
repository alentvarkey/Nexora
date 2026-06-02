import streamlit as st

from ai.rag_engine import ask_rag

def show():

    st.title("🤖 Placement RAG Chatbot")

    # Session state for chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    question = st.text_input(
        "Ask your placement question"
    )

    if st.button("Ask AI"):

        if question.strip() != "":

            # Get AI response
            answer = ask_rag(question)

            # Save user question
            st.session_state.chat_history.append(
                ("User", question)
            )

            # Save AI answer
            st.session_state.chat_history.append(
                ("AI", answer)
            )

        else:

            st.warning(
                "Please enter a question."
            )

    # Display chat history
    if st.session_state.chat_history:

        st.write("### Chat History")

        for role, message in st.session_state.chat_history:

            st.write(f"**{role}:** {message}")