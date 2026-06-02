import streamlit as st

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

        st.subheader("Existing Skills")
        st.write("Python")
        st.write("SQL")

        st.subheader("Missing Skills")
        st.write("Machine Learning")
        st.write("System Design")

        st.subheader("Recommendations")
        st.write("Learn ML Fundamentals")
        st.write("Practice DSA")