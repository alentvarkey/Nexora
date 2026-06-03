import streamlit as st

from ai.interview_engine import (
    evaluate_interview_answer,
    generate_interview_question,
)


def show():

    st.title("🤖 AI Mock Interview")

    domain = st.text_input(
        "Enter Interview Domain",
        placeholder="Example: AI, React, DevOps, Cyber Security..."
    )

    difficulty = st.selectbox(
        "Select Difficulty",
        ["easy", "medium", "hard"],
        index=1
    )

    if st.button("Start Interview"):

        if not domain.strip():
            st.warning("Please enter a domain.")
            return

        previous_questions = st.session_state.get(
            "interview_questions",
            []
        )

        with st.spinner("Generating interview question..."):

            question_data = generate_interview_question(
                domain,
                difficulty,
                previous_questions
            )

        st.session_state["interview_domain"] = domain
        st.session_state["interview_question_data"] = question_data
        st.session_state["interview_question_number"] = 1
        st.session_state["interview_questions"] = (
            previous_questions + [question_data["question"]]
        )

        st.session_state.pop("interview_evaluation", None)

        st.success(f"{domain} interview started!")

    question_data = st.session_state.get(
        "interview_question_data"
    )

    question_number = st.session_state.get(
        "interview_question_number",
        1
    )

    if question_data:

        st.write(f"### Question {question_number}")

        st.write(question_data["question"])

        st.subheader("Topic")
        st.write(question_data["topic"])

        expected_points = question_data.get(
            "expected_points",
            []
        )

        if expected_points:

            st.subheader("Expected Points")

            for item in expected_points:
                st.write(f"- {item}")

        answer = st.text_area(
            "Your Answer",
            key=f"answer_{question_number}"
        )

        if st.button("Submit Answer"):

            if not answer.strip():
                st.warning(
                    "Please enter your answer before submitting."
                )
                return

            with st.spinner("Evaluating answer..."):

                evaluation = evaluate_interview_answer(
                    st.session_state.get(
                        "interview_domain",
                        domain
                    ),
                    question_data["question"],
                    answer
                )

            st.session_state["interview_evaluation"] = evaluation
            st.session_state["interview_score"] = (
                evaluation["score"] * 10
            )

    evaluation = st.session_state.get(
        "interview_evaluation"
    )

    if evaluation:

        st.subheader("Score")

        st.metric(
            "Interview Score",
            f"{evaluation['score']}/10"
        )

        st.subheader("Correct Points")

        for item in evaluation["correct_points"]:
            st.write(f"✅ {item}")

        st.subheader("Missing Points")

        for item in evaluation["missing_points"]:
            st.write(f"⚠️ {item}")

        st.subheader("Improved Answer")
        st.write(evaluation["improved_answer"])

        st.subheader("Next Question")
        st.write(evaluation["next_question"])

        st.subheader("Summary")
        st.write(evaluation["summary"])