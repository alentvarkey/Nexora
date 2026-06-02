import streamlit as st

def show():
    st.title("🎓 AI Placement Prep Assistant")

    st.markdown("""
    Welcome to the Intelligent Placement Preparation System.

    This platform helps students prepare for placements through:
    - Resume Analysis
    - AI Mock Interviews
    - Placement Knowledge Chatbot
    - Skill Gap Analysis
    - Readiness Dashboard
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.info("📄 Resume Analyzer")
        st.info("💬 Placement Chatbot")

    with col2:
        st.info("🎤 AI Mock Interview")
        st.info("📊 Readiness Dashboard")