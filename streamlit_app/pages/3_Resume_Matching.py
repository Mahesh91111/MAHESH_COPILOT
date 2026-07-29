import streamlit as st
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.api_client import get, post

st.set_page_config(page_title="Resume Matching", page_icon="🎯", layout="wide")
st.title("🎯 Resume Matching")
st.markdown("Compare a candidate's resume against a job description using AI.")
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
tab1, tab2, tab3, tab4 = st.tabs(["🎯 Match Score", "📊 Skill Gap", "🏆 Recommendation", "⭐ Resume Score"])

with tab1:
    if st.button("🚀 Analyse Match", type="primary"):
        with st.spinner("AI is analyzing the match..."):
            result = post(f"/ranking/match/{resume_id}/{job_id}")
        if result:
            score = result.get("matching_score", 0)
            color = "green" if score >= 75 else "orange" if score >= 50 else "red"
            st.markdown(f"### Match Score: :{color}[{score}%]")
            st.progress(score / 100)
            col1, col2 = st.columns(2)
            with col1:
                st.success("✅ Matched Skills")
                for s in result.get("matched_skills", []):
                    st.write(f"• {s}")
            with col2:
                st.error("❌ Missing Skills")
                for s in result.get("missing_skills", []):
                    st.write(f"• {s}")
            st.markdown("#### 💪 Strengths")
            for s in result.get("strengths", []):
                st.write(f"• {s}")
            st.markdown("#### ⚠️ Weaknesses")
            for w in result.get("weaknesses", []):
                st.write(f"• {w}")

with tab2:
    if st.button("📊 Analyse Skill Gap", type="primary"):
        with st.spinner("Finding skill gaps..."):
            result = post(f"/ranking/skill-gap/{resume_id}/{job_id}")
        if result:
            st.markdown("#### ❌ Missing Skills")
            for s in result.get("missing_skills", []):
                st.write(f"• {s}")
            st.markdown("#### 📚 Recommended Courses")
            for c in result.get("courses", []):
                st.write(f"• {c}")
            st.markdown("#### 🗺 Learning Roadmap")
            for step in result.get("roadmap", []):
                st.write(f"• {step}")

with tab3:
    if st.button("🏆 Get Recommendation", type="primary"):
        with st.spinner("Getting AI recommendation..."):
            result = post(f"/ranking/recommendation/{resume_id}/{job_id}")
        if result:
            rec = result.get("recommendation", "N/A")
            if rec.upper() == "SELECT":
                st.success(f"✅ Recommendation: **{rec}**")
            else:
                st.error(f"❌ Recommendation: **{rec}**")
            st.info(f"**Reason:** {result.get('reason','N/A')}")

with tab4:
    if st.button("⭐ Get Resume Score", type="primary"):
        with st.spinner("Scoring resume..."):
            result = get(f"/ranking/resume-score/{resume_id}")
        if result:
            score = result.get("resume_score", 0)
            st.metric("Resume Score", f"{score}/100")
            st.progress(int(score) / 100)
            st.info(f"**Feedback:** {result.get('feedback','N/A')}")
