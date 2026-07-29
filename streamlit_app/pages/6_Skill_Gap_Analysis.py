import streamlit as st
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.api_client import get, post

st.set_page_config(page_title="Skill Gap Analysis", page_icon="📊", layout="wide")
st.title("📊 Skill Gap Analysis")
st.markdown("Identify missing skills between a candidate and a job, and get a learning roadmap.")
st.markdown("---")


def load_resumes():
    r = get("/resume/")
    if r and r.get("success"):
        return r.get("data", [])
    return []


def load_jobs():
    r = get("/jobs/")
    return r if r else []


resumes = load_resumes()
jobs    = load_jobs()

if not resumes:
    st.warning("⚠️ No resumes found. Please upload resumes first.")
    st.stop()
if not jobs:
    st.warning("⚠️ No jobs found. Please create job openings first.")
    st.stop()

resume_options = {f"[{r['id']}] {r['candidate_name']}": r['id'] for r in resumes}
job_options    = {f"[{j['id']}] {j['job_title']} — {j['department']}": j['id'] for j in jobs}

col1, col2 = st.columns(2)
with col1:
    selected_resume = st.selectbox("👤 Select Candidate", list(resume_options.keys()))
with col2:
    selected_job = st.selectbox("💼 Select Job", list(job_options.keys()))

resume_id = resume_options[selected_resume]
job_id    = job_options[selected_job]

st.markdown("---")

if st.button("📊 Analyse Skill Gap", type="primary"):
    with st.spinner("AI is identifying skill gaps..."):
        result = post(f"/ranking/skill-gap/{resume_id}/{job_id}")

    if result:
        missing_skills = result.get("missing_skills", [])
        courses        = result.get("courses", [])
        roadmap        = result.get("roadmap", [])

        col1, col2, col3 = st.columns(3)
        col1.metric("Missing Skills", len(missing_skills))
        col2.metric("Recommended Courses", len(courses))
        col3.metric("Roadmap Steps", len(roadmap))

        st.markdown("---")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### ❌ Missing Skills")
            if missing_skills:
                for skill in missing_skills:
                    st.error(f"• {skill}")
            else:
                st.success("No skill gaps found! Great match.")

            st.markdown("### 📚 Recommended Courses")
            if courses:
                for course in courses:
                    st.info(f"📖 {course}")
            else:
                st.write("No course recommendations.")

        with col2:
            st.markdown("### 🗺 Learning Roadmap")
            if roadmap:
                for i, step in enumerate(roadmap, 1):
                    st.markdown(f"""
                    <div style='background:#1e3a5f;padding:10px;border-radius:8px;margin:5px 0;'>
                        <b>Step {i}:</b> {step}
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.write("No roadmap available.")
