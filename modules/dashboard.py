import streamlit as st

from backend.dashboard_service import get_resume_scores

def show():

    st.title("📊 Placement Readiness Dashboard")

    # Fetch scores from database
    scores = get_resume_scores()

    # Default values
    resume_score = "Nil"
    interview_score = "Nil"
    skill_score = "Nil"
    overall_readiness = "Nil"

    progress_value = 0

    # If database has scores, use latest one
    if scores:

        latest_score = scores[-1][2]

        resume_score = latest_score

        try:

            score_num = int(
                latest_score.replace("/100", "")
            )

            interview_score = f"{score_num}/100"

            skill_score = f"{score_num}/100"

            overall_readiness = f"{score_num}%"

            progress_value = score_num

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

    # Progress and status
    if overall_readiness != "Nil":

        st.progress(progress_value)

        if progress_value >= 80:

            st.success(
                "You are placement-ready with minor improvements."
            )

        elif progress_value >= 50:

            st.warning(
                "You are making progress, but a few areas need focused work."
            )

        else:

            st.error(
                "You need more preparation before placement readiness."
            )

    else:

        st.info(
            "No analysis data available yet."
        )