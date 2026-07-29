import streamlit as st
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.api_client import get, post, put, delete

st.set_page_config(page_title="Job Management", page_icon="💼", layout="wide")
st.title("💼 Job Management")
st.markdown("Create, manage, and search job openings.")
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["➕ Create Job", "📋 All Jobs", "🔍 Search Jobs"])

with tab1:
    st.subheader("Create New Job Opening")
    col1, col2 = st.columns(2)
    with col1:
        job_title       = st.text_input("Job Title *", placeholder="e.g. AI Engineer")
        department      = st.text_input("Department *", placeholder="e.g. Technology")
        location        = st.text_input("Location", placeholder="e.g. Hyderabad")
        employment_type = st.selectbox("Employment Type", ["Full-Time", "Part-Time", "Contract", "Internship"])
        experience      = st.text_input("Experience Required", placeholder="e.g. 2+ years")
        salary          = st.text_input("Salary / CTC", placeholder="e.g. 10-15 LPA")
        status_val      = st.selectbox("Status", ["Open", "Closed", "On Hold"])
    with col2:
        required_skills    = st.text_area("Required Skills", placeholder="Python, FastAPI, SQL...", height=100)
        responsibilities   = st.text_area("Responsibilities", height=100)
        qualifications     = st.text_area("Qualifications", height=80)
        description        = st.text_area("Job Description", height=120)

    if st.button("💾 Create Job", type="primary"):
        if not job_title or not department:
            st.error("Job Title and Department are required.")
        else:
            payload = {
                "job_title": job_title, "department": department,
                "location": location, "employment_type": employment_type,
                "experience": experience, "salary": salary,
                "required_skills": required_skills, "responsibilities": responsibilities,
                "qualifications": qualifications, "description": description, "status": status_val
            }
            with st.spinner("Creating job..."):
                result = post("/jobs/", json=payload)
            if result:
                st.success(f"✅ Job **{result.get('job_title')}** created! ID: {result.get('id')}")

with tab2:
    if st.button("🔄 Refresh"):
        st.rerun()
    result = get("/jobs/")
    if result:
        if not result:
            st.warning("No jobs found.")
        else:
            st.success(f"Total Jobs: **{len(result)}**")
            for job in result:
                with st.expander(f"💼 [{job.get('id')}] {job.get('job_title')} — {job.get('department')} | {job.get('status','N/A')}"):
                    col1, col2 = st.columns(2)
                    col1.write(f"**Location:** {job.get('location','N/A')}")
                    col1.write(f"**Employment:** {job.get('employment_type','N/A')}")
                    col1.write(f"**Experience:** {job.get('experience','N/A')}")
                    col2.write(f"**Salary:** {job.get('salary','N/A')}")
                    col2.write(f"**Status:** {job.get('status','N/A')}")
                    st.write(f"**Required Skills:** {job.get('required_skills','N/A')}")
                    st.write(f"**Description:** {job.get('description','N/A')}")
                    bcol1, bcol2 = st.columns(2)
                    with bcol1:
                        if st.button(f"🔒 Close Job #{job.get('id')}", key=f"close_{job.get('id')}"):
                            res = put(f"/jobs/{job.get('id')}", json={"status": "Closed"})
                            if res:
                                st.success("Job closed!")
                                st.rerun()
                    with bcol2:
                        if st.button(f"🗑 Delete #{job.get('id')}", key=f"del_{job.get('id')}"):
                            res = delete(f"/jobs/{job.get('id')}")
                            if res:
                                st.success("Deleted!")
                                st.rerun()

with tab3:
    keyword = st.text_input("Search by keyword", placeholder="Python, AI, Manager...")
    if st.button("🔍 Search"):
        if keyword:
            with st.spinner("Searching..."):
                result = get(f"/jobs/search/{keyword}")
            if result:
                st.success(f"Found {len(result)} job(s)")
                for job in result:
                    st.markdown(f"**[{job.get('id')}] {job.get('job_title')}** — {job.get('department')} | {job.get('location')}")
