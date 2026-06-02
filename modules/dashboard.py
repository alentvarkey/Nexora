import streamlit as st

def show():

    st.title("📊 Placement Readiness Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Resume Score",
            "85"
        )

        st.metric(
            "Interview Score",
            "78"
        )

    with col2:
        st.metric(
            "Skill Score",
            "80"
        )

        st.metric(
            "Overall Readiness",
            "81%"
        )

    st.progress(81)

    st.success(
        "You are placement-ready with minor improvements."
    )