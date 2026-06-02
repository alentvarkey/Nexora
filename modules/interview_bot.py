import streamlit as st

def show():

    st.title("🎤 AI Mock Interview")

    domain = st.selectbox(
        "Select Domain",
        [
            "Python",
            "Java",
            "Web Development",
            "Data Science",
            "Machine Learning"
        ]
    )

    if st.button("Start Interview"):

        st.success(f"{domain} Interview Started")

        st.write("### Question 1")
        st.write("Explain Object Oriented Programming.")

        answer = st.text_area("Your Answer")

        if st.button("Submit Answer"):
            st.success("Answer submitted")