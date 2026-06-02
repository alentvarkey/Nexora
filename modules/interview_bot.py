import streamlit as st

from ai.interview_engine import (
    generate_question,
    evaluate_answer
)

def show():

    st.title("🎤 AI Mock Interview")

    # User enters any domain
    domain = st.text_input(
        "Enter Interview Domain",
        placeholder="Example: Cyber Security, DevOps, React, AI, Cloud..."
    )

    # Session state
    if "question" not in st.session_state:
        st.session_state.question = ""
    if "answer" not in st.session_state:
        st.session_state.answer = ""    

    # Generate question dynamically
    if st.button("Start Interview"):

        if domain.strip() != "":

            st.success(f"{domain} Interview Started")

            question = generate_question(domain)

            st.session_state.question = question

        else:

            st.warning(
                "Please enter a domain."
            )

    # Show generated question
    if st.session_state.question:

        st.write("### Question 1")

        st.write(st.session_state.question)

        answer = st.text_area(
            "Your Answer",
            value=st.session_state.answer
        )

        st.session_state.answer = answer

        # Evaluate answer
        if st.button("Submit Answer"):

            if answer.strip() != "":

                result = evaluate_answer(
                    st.session_state.question,
                    answer
                )

                st.subheader("AI Feedback")

                st.write(result)

            else:

                st.warning(
                    "Please enter your answer."
                )