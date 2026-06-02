import streamlit as st

from modules.home import show as home_page
from modules.resume_analyzer import show as resume_page
from modules.interview_bot import show as interview_page
from modules.rag_chatbot import show as chatbot_page
from modules.skill_gap import show as skill_page
from modules.dashboard import show as dashboard_page

st.set_page_config(
    page_title="AI Placement Prep Assistant",
    page_icon="🎓",
    layout="wide"
)

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Choose Module",
    [
        "Home",
        "Resume Analyzer",
        "Mock Interview",
        "Placement Chatbot",
        "Skill Gap Analysis",
        "Readiness Dashboard"
    ]
)

if page == "Home":
    home_page()

elif page == "Resume Analyzer":
    resume_page()

elif page == "Mock Interview":
    interview_page()

elif page == "Placement Chatbot":
    chatbot_page()

elif page == "Skill Gap Analysis":
    skill_page()

elif page == "Readiness Dashboard":
    dashboard_page()