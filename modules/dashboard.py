import streamlit as st

from backend.database import get_resume_scores

def show():

    st.title("📊 Placement Readiness Dashboard")

    # Fetch scores from database
    scores = get_resume_scores()

    # Default values
    resume_score = "Nil"
    interview_score = "Nil"
    skill_score = "Nil"
    overall_readiness = "Nil"

    # If database has scores, use latest one
    if scores:

        latest_score = scores[-1][2]

        resume_score = latest_score

        try:

            score_num = int(
                latest_score.replace("/100", "")
            )

            interview_score = score_num
            skill_score = score_num

            overall_readiness = f"{score_num}%"

        except:
            pass

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Resume Score",
            resume_score
        )

        st.metric(
            "Interview Score",
            interview_score
        )

    with col2:

        st.metric(
            "Skill Score",
            skill_score
        )

        st.metric(
            "Overall Readiness",
            overall_readiness
        )

    if overall_readiness != "Nil":

        st.progress(score_num)

        st.success(
            "You are placement-ready with minor improvements."
        )

    else:

        st.info(
            "No analysis data available yet."
        )