import streamlit as st


def show():

    st.title("Placement Readiness Dashboard")

    resume_score = st.session_state.get("resume_score")
    interview_score = st.session_state.get("interview_score")
    skill_score = st.session_state.get("skill_score")

    all_scores = [resume_score, interview_score, skill_score]
    has_all_scores = all(score is not None for score in all_scores)
    overall_readiness = round(sum(all_scores) / 3) if has_all_scores else None

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Resume Score",
            _format_score(resume_score)
        )

        st.metric(
            "Interview Score",
            _format_score(interview_score)
        )

    with col2:
        st.metric(
            "Skill Score",
            _format_score(skill_score)
        )

        st.metric(
            "Overall Readiness",
            f"{overall_readiness}%" if overall_readiness is not None else "Nil"
        )

    if overall_readiness is None:
        st.info(
            "Complete resume analysis, mock interview, and skill gap analysis to generate readiness."
        )
        return

    st.progress(overall_readiness)

    if overall_readiness >= 80:
        st.success("You are placement-ready with minor improvements.")
    elif overall_readiness >= 50:
        st.warning("You are making progress, but a few areas need focused work.")
    else:
        st.error("You need more preparation before placement readiness.")


def _format_score(score):
    if score is None:
        return "Nil"

    return f"{score}/100"
