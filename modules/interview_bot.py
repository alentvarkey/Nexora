import streamlit as st

from ai.interview_engine import (
    generate_question,
    evaluate_answer,
    evaluate_interview_answer,
    generate_interview_question,
)


def show():

    st.title("AI Mock Interview")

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
    difficulty = st.selectbox(
        "Select Difficulty",
        [
            "easy",
            "medium",
            "hard"
        ],
        index=1
    )

    if st.session_state.get("interview_question_data"):
        if st.button("Stop Interview"):
            _clear_interview_state()
            st.success("Interview stopped.")
            st.rerun()

    if st.button("Start Interview"):

        previous_questions = st.session_state.get("interview_questions", [])

        with st.spinner("Generating interview question..."):
            question_data = generate_interview_question(
                domain,
                difficulty,
                previous_questions
            )

        st.session_state["interview_domain"] = domain
        st.session_state["interview_question_data"] = question_data
        st.session_state["interview_question_number"] = 1
        st.session_state["interview_questions"] = previous_questions + [
            question_data["question"]
        ]
        st.session_state.pop("interview_evaluation", None)

        st.success(f"{domain} interview question generated.")

    question_data = st.session_state.get("interview_question_data")
    question_number = st.session_state.get("interview_question_number", 1)

    if question_data:
        st.write(f"### Question {question_number}")
        st.write(question_data["question"])

        st.subheader("Topic")
        st.write(question_data["topic"])

        expected_points = question_data.get("expected_points", [])
        if expected_points:
            st.subheader("Expected Points")
            for item in expected_points:
                st.write(f"- {item}")

        answer_key = f"interview_answer_{question_number}"
        answer = st.text_area("Your Answer", key=answer_key)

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
            if not answer.strip():
                st.warning("Please enter your answer before submitting.")
                return

            with st.spinner("Evaluating answer..."):
                evaluation = evaluate_interview_answer(
                    st.session_state.get("interview_domain", domain),
                    question_data["question"],
                    answer
                )

            st.session_state["interview_evaluation"] = evaluation
            st.session_state["interview_score"] = evaluation["score"] * 10

    evaluation = st.session_state.get("interview_evaluation")

    if evaluation:
        st.subheader("Score")
        st.metric("Interview Score", f"{evaluation['score']}/10")

        st.subheader("Correct Points")
        for item in evaluation["correct_points"]:
            st.write(f"- {item}")

        st.subheader("Missing Points")
        for item in evaluation["missing_points"]:
            st.write(f"- {item}")

        st.subheader("Improved Answer")
        st.write(evaluation["improved_answer"])

        st.subheader("Next Question")
        st.write(evaluation["next_question"])

        if evaluation["next_question"]:
            if st.button("Continue With Next Question"):
                _continue_with_next_question(
                    evaluation["next_question"],
                    question_data,
                    difficulty,
                    question_number
                )
                st.rerun()

        st.subheader("Summary")
        st.write(evaluation["summary"])


def _continue_with_next_question(
    next_question: str,
    current_question_data: dict,
    difficulty: str,
    question_number: int,
):
    next_question_data = {
        "question": next_question,
        "topic": current_question_data.get("topic", "Follow-up"),
        "difficulty": difficulty,
        "expected_points": [],
        "summary": "Follow-up question based on your previous answer.",
    }

    st.session_state["interview_question_data"] = next_question_data
    st.session_state["interview_question_number"] = question_number + 1
    st.session_state["interview_questions"] = (
        st.session_state.get("interview_questions", []) + [next_question]
    )
    st.session_state.pop("interview_evaluation", None)


def _clear_interview_state():
    keys_to_remove = [
        key
        for key in st.session_state
        if key.startswith("interview_")
    ]

    for key in keys_to_remove:
        st.session_state.pop(key, None)
