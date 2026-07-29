import streamlit as st
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.api_client import get, post, delete

st.set_page_config(page_title="Candidate Ranking", page_icon="🏆", layout="wide")
st.title("🏆 Candidate Ranking")
st.markdown("Rank all candidates for a job opening automatically using AI.")
st.markdown("---")


def load_jobs():
    r = get("/jobs/")
    return r if r else []


jobs = load_jobs()
if not jobs:
    st.warning("⚠️ No jobs found. Please create job openings first.")
    st.stop()

job_options = {f"[{j['id']}] {j['job_title']} — {j['department']}": j['id'] for j in jobs}
selected_job = st.selectbox("💼 Select Job", list(job_options.keys()))
job_id = job_options[selected_job]

st.markdown("---")
tab1, tab2, tab3 = st.tabs(["🚀 Rank Candidates", "📋 View Rankings", "🏅 Top Candidates"])

with tab1:
    st.info("Click below to rank ALL uploaded candidates for the selected job using AI.")
    if st.button("🚀 Rank All Candidates", type="primary"):
        with st.spinner("AI is ranking all candidates... this may take a moment."):
            result = post(f"/ranking/job/{job_id}/rank")
        if result:
            st.success("✅ Ranking complete!")
            st.json(result)

with tab2:
    if st.button("🔄 Load Rankings"):
        with st.spinner("Loading rankings..."):
            result = get(f"/ranking/job/{job_id}")
        if result:
            rankings = result if isinstance(result, list) else result.get("data", [])
            if not rankings:
                st.warning("No rankings found. Run 'Rank All Candidates' first.")
            else:
                st.success(f"Total Ranked Candidates: **{len(rankings)}**")
                for i, r in enumerate(rankings, 1):
                    medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"#{i}"
                    with st.expander(f"{medal} Rank {r.get('rank', i)} — {r.get('candidate_name', 'N/A')} | Score: {r.get('matching_score', 0)}%"):
                        col1, col2 = st.columns(2)
                        col1.metric("Match Score", f"{r.get('matching_score', 0)}%")
                        col2.metric("Resume Score", f"{r.get('resume_score', 0)}/100")
                        st.progress(int(r.get("matching_score", 0)) / 100)
                        st.write(f"**Matched Skills:** {', '.join(r.get('matched_skills', []))}")
                        st.write(f"**Missing Skills:** {', '.join(r.get('missing_skills', []))}")
                        st.write(f"**Recommendation:** {r.get('recommendation','N/A')}")
                        st.write(f"**Reason:** {r.get('reason','N/A')}")

with tab3:
    limit = st.slider("Number of Top Candidates", min_value=1, max_value=20, value=5)
    if st.button("🏅 Get Top Candidates"):
        with st.spinner("Fetching top candidates..."):
            result = get(f"/ranking/job/{job_id}/top", params={"limit": limit})
        if result:
            candidates = result if isinstance(result, list) else result.get("data", [])
            if not candidates:
                st.warning("No rankings yet. Run ranking first.")
            else:
                for i, c in enumerate(candidates, 1):
                    medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"#{i}"
                    st.markdown(f"{medal} **{c.get('candidate_name','N/A')}** — Score: **{c.get('matching_score',0)}%** | {c.get('recommendation','N/A')}")
