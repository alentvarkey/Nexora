import streamlit as st

from backend.resume_parser import extract_resume_text
from ai.resume_engine import analyze_resume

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