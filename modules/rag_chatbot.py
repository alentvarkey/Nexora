import streamlit as st

def show():

    st.title("💬 Placement Chatbot")

    question = st.text_input(
        "Ask a placement-related question"
    )

    if st.button("Ask"):

        st.write("### AI Response")

        st.info(
            "Chatbot response will appear here"
        )