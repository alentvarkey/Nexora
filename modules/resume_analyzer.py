import streamlit as st

def show():

    st.title("📄 Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf"]
    )

    if uploaded_file:
        st.success("Resume uploaded successfully!")

    if st.button("Analyze Resume"):

        st.metric("Resume Score", "85/100")

        st.subheader("Strengths")
        st.write("✅ Good technical skills")
        st.write("✅ Relevant projects")

        st.subheader("Areas for Improvement")
        st.write("⚠ Add certifications")
        st.write("⚠ Improve project descriptions")