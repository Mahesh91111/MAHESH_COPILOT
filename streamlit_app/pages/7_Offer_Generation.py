import streamlit as st
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.api_client import get, post, put, delete

st.set_page_config(page_title="Offer Generation", page_icon="📝", layout="wide")
st.title("📝 Offer Letter Generation")
st.markdown("Generate professional AI-powered offer letters for selected candidates.")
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
    st.warning("⚠️ No resumes found.")
    st.stop()
if not jobs:
    st.warning("⚠️ No jobs found.")
    st.stop()

tab1, tab2 = st.tabs(["📝 Generate Offer", "📋 All Offers"])

with tab1:
    resume_options = {f"[{r['id']}] {r['candidate_name']}": r['id'] for r in resumes}
    job_options    = {f"[{j['id']}] {j['job_title']} — {j['department']}": j['id'] for j in jobs}

    col1, col2 = st.columns(2)
    with col1:
        selected_resume = st.selectbox("👤 Select Candidate", list(resume_options.keys()))
        selected_job    = st.selectbox("💼 Select Job", list(job_options.keys()))
        joining_date    = st.date_input("📅 Joining Date")
    with col2:
        company_name = st.text_input("🏢 Company Name", value="AI HR Copilot Pvt Ltd")
        hr_name      = st.text_input("👤 HR Manager Name", value="HR Manager")

    resume_id = resume_options[selected_resume]
    job_id    = job_options[selected_job]

    if st.button("📝 Generate Offer Letter", type="primary"):
        with st.spinner("AI is generating the offer letter..."):
            result = post(
                f"/offer/generate/{resume_id}/{job_id}",
                params={
                    "joining_date": str(joining_date),
                    "company_name": company_name,
                    "hr_name": hr_name
                }
            )
        if result:
            offer_text = result.get("offer_letter", "")
            st.success("✅ Offer Letter Generated!")
            st.markdown("---")
            st.markdown("### 📄 Offer Letter")
            st.text_area("Offer Letter Content", value=offer_text, height=500)
            st.download_button(
                label="⬇️ Download Offer Letter",
                data=offer_text,
                file_name=f"offer_{resume_id}_{job_id}.txt",
                mime="text/plain"
            )

with tab2:
    if st.button("🔄 Refresh Offers"):
        st.rerun()

    result = get("/offer/")
    if result:
        offers = result if isinstance(result, list) else result.get("data", [])
        if not offers:
            st.warning("No offers generated yet.")
        else:
            st.success(f"Total Offers: **{len(offers)}**")
            for offer in offers:
                with st.expander(f"📝 Offer #{offer.get('id')} — {offer.get('candidate_name','N/A')} | Status: {offer.get('status','N/A')}"):
                    col1, col2 = st.columns(2)
                    col1.write(f"**Candidate:** {offer.get('candidate_name','N/A')}")
                    col1.write(f"**Job Title:** {offer.get('job_title','N/A')}")
                    col2.write(f"**Joining Date:** {offer.get('joining_date','N/A')}")
                    col2.write(f"**Status:** {offer.get('status','N/A')}")
                    st.text_area("Offer Letter", value=offer.get("offer_letter",""), height=200, key=f"offer_{offer.get('id')}")

                    new_status = st.selectbox(
                        "Update Status",
                        ["GENERATED", "SENT", "ACCEPTED", "REJECTED"],
                        key=f"status_{offer.get('id')}"
                    )
                    bcol1, bcol2 = st.columns(2)
                    with bcol1:
                        if st.button("💾 Update Status", key=f"upd_{offer.get('id')}"):
                            res = put(f"/offer/status/{offer.get('id')}", params={"status_value": new_status})
                            if res:
                                st.success("Status updated!")
                                st.rerun()
                    with bcol2:
                        if st.button("🗑 Delete Offer", key=f"del_offer_{offer.get('id')}"):
                            res = delete(f"/offer/{offer.get('id')}")
                            if res:
                                st.success("Deleted!")
                                st.rerun()
