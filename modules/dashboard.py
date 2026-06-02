import streamlit as st


def show():

    st.title("Placement Readiness Dashboard")

    resume_score = st.session_state.get("resume_score", 0)
    interview_score = st.session_state.get("interview_score", 0)
    skill_score = st.session_state.get("skill_score", 0)

    available_scores = [
        score
        for score in [resume_score, interview_score, skill_score]
        if score > 0
    ]
    overall = round(sum(available_scores) / len(available_scores)) if available_scores else 0

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Resume Score",
            f"{resume_score}/100"
        )

        st.metric(
            "Interview Score",
            f"{interview_score}/100"
        )

    with col2:
        st.metric(
            "Skill Score",
            f"{skill_score}/100"
        )

        st.metric(
            "Overall Readiness",
            f"{overall}%"
        )

    st.progress(overall)

    if overall >= 80:
        st.success("You are placement-ready with minor improvements.")
    elif overall >= 50:
        st.warning("You are making progress, but a few areas need focused work.")
    elif overall > 0:
        st.error("You need more preparation before placement readiness.")
    else:
        st.info("Complete resume, interview, and skill gap analysis to generate readiness.")
