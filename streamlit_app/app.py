import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(__file__))

from config import APP_TITLE, APP_ICON, APP_VERSION

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.main-title { font-size: 40px; font-weight: bold; color: #0E76A8; }
.sub-title  { font-size: 20px; color: gray; }
.feature-card { background: #1e3a5f; padding: 15px; border-radius: 10px; margin: 5px 0; }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title(f"{APP_ICON} {APP_TITLE}")
    st.caption(f"v{APP_VERSION}")
    st.success("FastAPI + Groq + Pinecone + Streamlit")
    st.markdown("---")
    st.markdown("### 📌 Modules")
    st.write("📄 Resume Upload")
    st.write("💼 Job Management")
    st.write("🎯 Resume Matching")
    st.write("🏆 Candidate Ranking")
    st.write("🎤 Interview Questions")
    st.write("📊 Skill Gap Analysis")
    st.write("📝 Offer Letter")
    st.write("🤖 HR Chatbot")
    st.markdown("---")
    st.info("👆 Select a page from above to get started.")

# Header
st.markdown('<p class="main-title">🤖 AI HR Copilot</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Enterprise AI-Powered Recruitment Platform</p>', unsafe_allow_html=True)
st.divider()

# Overview
st.markdown("""
### 👋 Welcome to AI HR Copilot

An end-to-end AI-powered HR platform built with **FastAPI + Groq LLM + Streamlit**.

Automates the entire recruitment lifecycle — from resume parsing to offer letter generation.
""")

st.divider()

# Features Grid
st.header("🚀 Features")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.success("📄 Resume Upload")
    st.caption("AI extracts candidate info from PDF/DOCX automatically")
with col2:
    st.success("💼 Job Management")
    st.caption("Create, update, search and manage job openings")
with col3:
    st.success("🎯 Resume Matching")
    st.caption("AI scores resume against job description")
with col4:
    st.success("🏆 Candidate Ranking")
    st.caption("Rank all candidates for a job automatically")

col5, col6, col7, col8 = st.columns(4)
with col5:
    st.info("🎤 Interview Questions")
    st.caption("Generate technical, HR, coding & scenario questions")
with col6:
    st.info("📊 Skill Gap Analysis")
    st.caption("Find missing skills and get a learning roadmap")
with col7:
    st.info("📝 Offer Generation")
    st.caption("Auto-generate professional offer letters")
with col8:
    st.info("🤖 HR Chatbot")
    st.caption("Ask HR policy questions with RAG + Pinecone")

st.divider()

# How to Use
st.header("📌 How to Use")
steps = [
    ("1️⃣", "Resume Upload", "Upload PDF/DOCX resumes — AI extracts all candidate details"),
    ("2️⃣", "Job Management", "Create job openings with skills, responsibilities, salary"),
    ("3️⃣", "Resume Matching", "Compare candidates against jobs with AI scoring"),
    ("4️⃣", "Candidate Ranking", "Auto-rank all candidates for a specific job"),
    ("5️⃣", "Interview Questions", "Generate questions tailored to resume + job"),
    ("6️⃣", "Skill Gap Analysis", "Find missing skills and get course recommendations"),
    ("7️⃣", "Offer Generation", "Generate and manage professional offer letters"),
    ("8️⃣", "HR Chatbot", "Upload HR policy docs and ask questions via RAG"),
]
for icon, title, desc in steps:
    st.markdown(f"**{icon} {title}** — {desc}")

st.divider()

# Tech Stack
st.header("🛠 Technology Stack")
t1, t2, t3 = st.columns(3)
with t1:
    st.subheader("Backend")
    st.write("• Python 3.11+")
    st.write("• FastAPI")
    st.write("• SQLAlchemy + MySQL")
    st.write("• Alembic Migrations")
with t2:
    st.subheader("AI / ML")
    st.write("• Groq LLaMA 3.3 70B")
    st.write("• LangChain")
    st.write("• Pinecone Vector DB")
    st.write("• Sentence Transformers")
with t3:
    st.subheader("Frontend")
    st.write("• Streamlit")
    st.write("• FastAPI Swagger UI")

st.divider()

# Quick Links
col1, col2, col3 = st.columns(3)
with col1:
    st.info("🔗 Backend API: http://127.0.0.1:8000")
with col2:
    st.info("📖 Swagger Docs: http://127.0.0.1:8000/docs")
with col3:
    st.info("🤖 LLM: Groq LLaMA 3.3 70B")

st.divider()
st.caption("AI HR Copilot © 2026 | Built with FastAPI + LangChain + Groq + Pinecone + Streamlit")
