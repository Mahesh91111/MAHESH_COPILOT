import streamlit as st
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.api_client import get, post, delete

st.set_page_config(page_title="Resume Upload", page_icon="📄", layout="wide")
st.title("📄 Resume Upload")
st.markdown("Upload candidate resumes in PDF or DOCX format. AI will auto-extract all details.")
st.markdown("---")

tab1, tab2 = st.tabs(["📤 Upload Resume", "📋 All Resumes"])

with tab1:
    uploaded_file = st.file_uploader("Choose a Resume (PDF or DOCX)", type=["pdf", "docx"])
    if uploaded_file:
        st.info(f"File selected: **{uploaded_file.name}**")
        if st.button("🚀 Upload & Analyze", type="primary"):
            with st.spinner("Uploading and analyzing resume with AI..."):
                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                result = post("/resume/upload", files=files)
            if result and result.get("success"):
                st.success("✅ Resume uploaded and analyzed successfully!")
                data = result.get("data", {})
                col1, col2, col3 = st.columns(3)
                col1.metric("Candidate", data.get("candidate_name", "N/A"))
                col2.metric("Experience", data.get("total_experience", "N/A"))
                col3.metric("Resume Score", f"{data.get('resume_score', 0)}/100")
                st.markdown("#### 📧 Contact")
                st.write(f"**Email:** {data.get('email', 'N/A')}  |  **Phone:** {data.get('phone', 'N/A')}")
                st.markdown("#### 🛠 Skills")
                st.write(data.get("skills", "N/A"))
                st.markdown("#### 🎓 Education")
                st.write(data.get("education", "N/A"))
                st.markdown("#### 🤖 AI Summary")
                st.info(data.get("ai_summary", "N/A"))

with tab2:
    if st.button("🔄 Refresh List"):
        st.rerun()
    result = get("/resume/")
    if result and result.get("success"):
        resumes = result.get("data", [])
        if not resumes:
            st.warning("No resumes found. Upload a resume first.")
        else:
            st.success(f"Total Resumes: **{len(resumes)}**")
            for r in resumes:
                with st.expander(f"👤 {r.get('candidate_name','N/A')} — {r.get('total_experience','N/A')} | Score: {r.get('resume_score',0)}/100"):
                    col1, col2 = st.columns(2)
                    col1.write(f"**Email:** {r.get('email','N/A')}")
                    col1.write(f"**Phone:** {r.get('phone','N/A')}")
                    col2.write(f"**Resume ID:** {r.get('id')}")
                    col2.write(f"**File:** {r.get('file_name','N/A')}")
                    st.write(f"**Skills:** {r.get('skills','N/A')}")
                    st.write(f"**Education:** {r.get('education','N/A')}")
                    st.info(f"**AI Summary:** {r.get('ai_summary','N/A')}")
                    if st.button(f"🗑 Delete Resume #{r.get('id')}", key=f"del_resume_{r.get('id')}"):
                        res = delete(f"/resume/{r.get('id')}")
                        if res and res.get("success"):
                            st.success("Deleted!")
                            st.rerun()
