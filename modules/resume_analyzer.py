import streamlit as st

from ai.resume_engine import analyze_resume_file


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

        st.session_state["resume_score"] = result["score"]

        st.metric("Resume Score", f"{result['score']}/100")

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
        st.write(", ".join(result["ats_keywords"]))

        st.subheader("Project Suggestions")
        for item in result["project_suggestions"]:
            st.write(f"- {item}")

        st.subheader("Summary")
        st.write(result["summary"])
