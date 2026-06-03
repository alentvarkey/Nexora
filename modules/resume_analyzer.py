import streamlit as st

from ai.resume_engine import analyze_resume_file
from backend.database import save_resume_score


def show():

    st.title("📄 Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf"]
    )

    if uploaded_file:
        st.success("Resume uploaded successfully!")

    if st.button("Analyze Resume"):

        if not uploaded_file:
            st.warning("Please upload a resume first.")
            return

        with st.spinner("Analyzing resume..."):

            result = analyze_resume_file(uploaded_file)

        # ✅ SAVE TO DATABASE (NEW FIX)
        save_resume_score(
            "user",
            f"{result['score']}/100"
        )

        # Store in session
        st.session_state["resume_score"] = result["score"]

        st.metric(
            "Resume Score",
            f"{result['score']}/100"
        )

        st.subheader("Strengths")
        for item in result["strengths"]:
            st.write(f"✅ {item}")

        st.subheader("Areas for Improvement")
        for item in result["improvements"]:
            st.write(f"⚠️ {item}")

        st.subheader("Missing Skills")
        for item in result["missing_skills"]:
            st.write(f"- {item}")

        st.subheader("ATS Keywords")

        if result["ats_keywords"]:
            st.write(", ".join(result["ats_keywords"]))
        else:
            st.write("No keywords found.")

        st.subheader("Project Suggestions")
        for item in result["project_suggestions"]:
            st.write(f"- {item}")

        st.subheader("Summary")
        st.write(result["summary"])