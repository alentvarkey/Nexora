import streamlit as st


from backend.resume_parser import extract_resume_text
from ai.resume_engine import analyze_resume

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


        if uploaded_file is not None:

            # Extract text from PDF
            resume_text = extract_resume_text(uploaded_file)

            # Send to AI analyzer
            result = analyze_resume(resume_text)

            # Display AI result
            st.metric("Resume Score", result["score"])

            st.subheader("Strengths")
            for item in result["strengths"]:
                st.write(f"✅ {item}")

            st.subheader("Areas for Improvement")
            for item in result["improvements"]:
                st.write(f"⚠ {item}")

        else:
            st.warning("Please upload a resume first.")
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

