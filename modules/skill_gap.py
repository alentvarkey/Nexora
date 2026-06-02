import streamlit as st

from ai.skill_gap_engine import analyze_skill_gap


def show():

    st.title("🧠 Skill Gap Analysis")

    role = st.selectbox(
        "Target Role",
        [
            "Software Engineer",
            "Data Analyst",
            "Data Scientist",
            "Frontend Developer",
            "Backend Developer"
        ]
    )

    current_skills = st.text_area(
        "Enter Current Skills"
    )

    if st.button("Analyze Skills"):

        if not current_skills.strip():
            st.warning("Please enter your current skills first.")
            return

        with st.spinner("Analyzing skill gap..."):
            result = analyze_skill_gap(role, current_skills)

        total_gaps = (
            len(result["missing_technical_skills"])
            + len(result["missing_soft_skills"])
        )
        skill_score = max(0, min(100, 100 - (total_gaps * 8)))
        st.session_state["skill_score"] = skill_score

        st.metric("Skill Score", f"{skill_score}/100")

        st.subheader("Existing Skills")
        for item in result["existing_skills"]:
            st.write(f"- {item}")

        st.subheader("Missing Technical Skills")
        for item in result["missing_technical_skills"]:
            st.write(f"- {item}")

        st.subheader("Missing Soft Skills")
        for item in result["missing_soft_skills"]:
            st.write(f"- {item}")

        st.subheader("30-Day Learning Plan")
        for item in result["learning_plan"]:
            st.write(f"- {item}")

        st.subheader("Project Recommendations")
        for item in result["project_recommendations"]:
            st.write(f"- {item}")

        st.subheader("Interview Priorities")
        for item in result["interview_priorities"]:
            st.write(f"- {item}")

        st.subheader("Summary")
        st.write(result["summary"])
