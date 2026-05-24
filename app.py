import streamlit as st
import os
import tempfile
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv
from memory import Memory
from agent import TalentAgent
from tools import parse_pdf, load_linkedin_mock

load_dotenv()

st.set_page_config(page_title="Talent Compass", layout="wide")

st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
        color: #1a1a2e;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #6c6c6c;
        margin-bottom: 2rem;
        border-bottom: 2px solid #e0e0e0;
        padding-bottom: 0.5rem;
    }
    .card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        margin-bottom: 1rem;
        border: 1px solid #eef2f6;
    }
    .fit-score-high {
        color: #2ecc71;
        font-weight: 700;
        font-size: 1.2rem;
    }
    .fit-score-low {
        color: #e74c3c;
        font-weight: 700;
    }
    .redirect-badge {
        background: #f39c12;
        color: white;
        border-radius: 20px;
        padding: 4px 12px;
        display: inline-block;
        font-size: 0.8rem;
        margin-top: 8px;
    }
    .candidate-name {
        font-size: 1.1rem;
        font-weight: 600;
        color: #1a1a2e;
    }
    .stButton > button {
        background-color: #4361ee;
        color: white;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 500;
        border: none;
    }
    .stButton > button:hover {
        background-color: #3a56d4;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">Talent Compass</div>',
            unsafe_allow_html=True)
st.markdown('<div class="sub-header">Agentic Recruiter • Find & Redirect Talent Intelligently</div>',
            unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### Job Description")
    jd_input = st.text_area("Paste job description here", height=200,
                            placeholder="Example: We are looking for an AI Engineer with experience in Python, LLMs, and agent frameworks...")

    multi_jd = st.checkbox("Multiple JDs (Advanced)",
                           help="Upload up to 3 job descriptions")
    jd_list = []
    if multi_jd:
        jd2 = st.text_area("Job Description 2", height=100)
        jd3 = st.text_area("Job Description 3", height=100)
        jd_list = [j for j in [jd_input, jd2, jd3] if j.strip()]
    else:
        if jd_input.strip():
            jd_list = [jd_input]

    st.markdown("---")
    st.markdown("### Candidates")

    uploaded_files = st.file_uploader("Upload Resumes (PDF)", type=[
                                      "pdf"], accept_multiple_files=True)
    linkedin_url = st.text_input(
        "LinkedIn Profile URL (Mock)", placeholder="https://linkedin.com/in/alice")

    st.markdown("---")
    st.markdown("### How it works")
    st.markdown("""
    1. Agent analyzes each candidate against JD
    2. Calculates fit score using semantic matching
    3. Identifies strengths and weaknesses
    4. Suggests alternative roles for low-fit candidates
    5. Stores results in memory for future searches
    """)

candidates = []

if uploaded_files:
    for file in uploaded_files:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(file.getvalue())
            tmp_path = tmp.name
        text = parse_pdf(tmp_path)
        candidates.append({"name": file.name.replace(
            ".pdf", ""), "text": text, "type": "pdf"})
        os.unlink(tmp_path)

if linkedin_url.strip():
    profile = load_linkedin_mock(linkedin_url)
    cand_text = f"{profile['name']}\n{profile['headline']}\nSkills: {', '.join(profile['skills'])}\nExperience: {profile['experience']}\nSummary: {profile['summary']}"
    candidates.append(
        {"name": profile['name'], "text": cand_text, "type": "linkedin", "url": linkedin_url})

if st.button("Run Agent Analysis", type="primary") and jd_list and candidates:
    memory = Memory()
    agent = TalentAgent(memory)
    primary_jd = jd_list[0]
    jd_hash = memory.store_search(primary_jd)

    results = []
    with st.spinner("Analyzing candidates..."):
        for cand in candidates:
            analysis = agent.analyse_candidate(
                primary_jd, cand["text"], cand["name"])
            results.append(analysis)
            memory.store_evaluation(jd_hash, cand["name"], analysis["fit_score"],
                                    str(analysis["strengths"]), str(
                                        analysis["weaknesses"]),
                                    analysis["suggested_alternative"] or "")

    st.markdown("## Analysis Results")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Strong Matches")
        high_fit = [r for r in results if r["fit_score"] >= 65]
        if high_fit:
            for r in high_fit:
                with st.container():
                    st.markdown(f'<div class="card">', unsafe_allow_html=True)
                    st.markdown(
                        f'<span class="candidate-name">{r["name"]}</span>', unsafe_allow_html=True)
                    st.markdown(
                        f'<span class="fit-score-high">Fit Score: {r["fit_score"]}%</span>', unsafe_allow_html=True)
                    st.markdown(f'**Strengths:** {", ".join(r["strengths"])}')
                    st.markdown(
                        f'**Weaknesses:** {", ".join(r["weaknesses"])}')
                    st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.info("No strong matches found (above 65%)")

    with col2:
        st.markdown("### Needs Review")
        low_fit = [r for r in results if r["fit_score"] < 65]
        if low_fit:
            for r in low_fit:
                with st.container():
                    st.markdown(f'<div class="card">', unsafe_allow_html=True)
                    st.markdown(
                        f'<span class="candidate-name">{r["name"]}</span>', unsafe_allow_html=True)
                    st.markdown(
                        f'<span class="fit-score-low">Fit Score: {r["fit_score"]}%</span>', unsafe_allow_html=True)
                    st.markdown(
                        f'**Weaknesses:** {", ".join(r["weaknesses"])}')
                    if r["suggested_alternative"]:
                        st.markdown(
                            f'<span class="redirect-badge">Suggested Alternative: {r["suggested_alternative"]}</span>', unsafe_allow_html=True)
                        if st.button(f"Generate Email for {r['name']}", key=r['name']):
                            email_draft = f"""Dear {r['name']},

Thank you for your application. While your profile doesn't fully match the current role, we believe your skills would be valuable for a {r['suggested_alternative']} position.

Would you be interested in exploring this opportunity?

Best regards,
Recruiting Team"""
                            st.text_area(
                                "Email Draft", value=email_draft, height=150)
                    st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.info("All candidates show good fit")

    st.markdown("---")
    st.markdown("### Fit Score Overview")
    df = pd.DataFrame(results)
    fig = px.bar(df, x="name", y="fit_score", title="Candidate Fit Scores",
                 color="fit_score", color_continuous_scale="RdYlGn",
                 labels={"fit_score": "Match Percentage", "name": "Candidate"})
    fig.update_layout(height=400, margin=dict(l=0, r=0, t=40, b=0))
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.info("Memory Active: Past job searches and candidate evaluations are stored. Future similar job descriptions will recall previous redirect suggestions.")
    st.caption("Future Integration: Real LinkedIn OAuth for live profile fetching, automated application workflows, and bulk candidate processing.")

elif st.button("Run Agent Analysis", type="primary"):
    st.warning(
        "Please provide at least one job description and one candidate (PDF or LinkedIn URL)")

st.markdown("---")
st.caption("Talent Compass | AI-Powered Recruiter Agent")
