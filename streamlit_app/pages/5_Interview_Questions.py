import streamlit as st
import sys, os, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.api_client import get, post

st.set_page_config(page_title="Interview Questions", page_icon="🎤", layout="wide")
st.title("🎤 Interview Questions Generator")
st.markdown("Generate AI-powered interview questions based on a candidate's resume and job description.")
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

resume_options = {f"[{r['id']}] {r['candidate_name']}": r for r in resumes}
job_options    = {f"[{j['id']}] {j['job_title']} — {j['department']}": j for j in jobs}

col1, col2 = st.columns(2)
with col1:
    selected_resume_key = st.selectbox("👤 Select Candidate", list(resume_options.keys()))
with col2:
    selected_job_key = st.selectbox("💼 Select Job", list(job_options.keys()))

resume_data = resume_options[selected_resume_key]
job_data    = job_options[selected_job_key]

st.markdown("---")
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎯 All Questions", "⚙️ Technical", "👥 HR", "💻 Coding", "🧩 Scenario"
])

payload = {
    "resume": {
        "candidate_name": resume_data.get("candidate_name"),
        "skills":         resume_data.get("skills"),
        "experience":     resume_data.get("total_experience"),
        "education":      resume_data.get("education"),
        "summary":        resume_data.get("ai_summary"),
    },
    "job_description": f"""
    Job Title: {job_data.get('job_title')}
    Department: {job_data.get('department')}
    Required Skills: {job_data.get('required_skills')}
    Experience: {job_data.get('experience')}
    Description: {job_data.get('description')}
    """
}

with tab1:
    if st.button("🚀 Generate All Questions", type="primary"):
        with st.spinner("AI is generating interview questions..."):
            result = post("/interview/generate", json=payload)
        if result and result.get("success"):
            data = result.get("data", {})
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("#### ⚙️ Technical Questions")
                for i, q in enumerate(data.get("technical_questions", []), 1):
                    st.write(f"**{i}.** {q}")
                st.markdown("#### 👥 HR Questions")
                for i, q in enumerate(data.get("hr_questions", []), 1):
                    st.write(f"**{i}.** {q}")
            with col2:
                st.markdown("#### 💻 Coding Questions")
                for i, q in enumerate(data.get("coding_questions", []), 1):
                    st.write(f"**{i}.** {q}")
                st.markdown("#### 🧩 Scenario Questions")
                for i, q in enumerate(data.get("scenario_questions", []), 1):
                    st.write(f"**{i}.** {q}")

with tab2:
    if st.button("⚙️ Generate Technical Questions", type="primary"):
        with st.spinner("Generating technical questions..."):
            result = post("/interview/technical", json=payload)
        if result and result.get("success"):
            for i, q in enumerate(result.get("technical_questions", []), 1):
                st.write(f"**{i}.** {q}")

with tab3:
    if st.button("👥 Generate HR Questions", type="primary"):
        with st.spinner("Generating HR questions..."):
            result = post("/interview/hr", json=payload)
        if result and result.get("success"):
            for i, q in enumerate(result.get("hr_questions", []), 1):
                st.write(f"**{i}.** {q}")

with tab4:
    if st.button("💻 Generate Coding Questions", type="primary"):
        with st.spinner("Generating coding questions..."):
            result = post("/interview/coding", json=payload)
        if result and result.get("success"):
            for i, q in enumerate(result.get("coding_questions", []), 1):
                st.write(f"**{i}.** {q}")

with tab5:
    if st.button("🧩 Generate Scenario Questions", type="primary"):
        with st.spinner("Generating scenario questions..."):
            result = post("/interview/scenario", json=payload)
        if result and result.get("success"):
            for i, q in enumerate(result.get("scenario_questions", []), 1):
                st.write(f"**{i}.** {q}")

st.markdown("---")
st.subheader("🔁 Follow-up Questions")
followup_q = st.text_input("Enter a question to generate follow-ups:")
if st.button("Generate Follow-up Questions"):
    if followup_q:
        with st.spinner("Generating follow-up questions..."):
            result = post("/interview/followup", json={"question": followup_q})
        if result and result.get("success"):
            for i, q in enumerate(result.get("follow_up_questions", []), 1):
                st.write(f"**{i}.** {q}")

st.markdown("---")
st.subheader("📝 Evaluate Candidate Answer")
eval_q = st.text_input("Question:")
eval_a = st.text_area("Candidate's Answer:")
if st.button("Evaluate Answer"):
    if eval_q and eval_a:
        with st.spinner("Evaluating answer..."):
            result = post("/interview/evaluate", json={"question": eval_q, "answer": eval_a})
        if result and result.get("success"):
            ev = result.get("evaluation", {})
            st.metric("Score", f"{ev.get('score', 0)}/100")
            st.success(f"**Feedback:** {ev.get('feedback','N/A')}")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Strengths:**")
                for s in ev.get("strengths", []):
                    st.write(f"• {s}")
            with col2:
                st.markdown("**Weaknesses:**")
                for w in ev.get("weaknesses", []):
                    st.write(f"• {w}")
