"""
app.py
------
Streamlit front-end for the Job Application Assistant crew.

Run locally with:
    streamlit run app.py

Deploy for free at https://share.streamlit.io by pointing it at
this file in your GitHub repo.
"""

import streamlit as st
from crew import run
from resume_parser import extract_text

st.set_page_config(page_title="Job Application Assistant", page_icon="📝", layout="centered")

st.markdown("""
<style>
    .main .block-container { padding-top: 2.5rem; max-width: 720px; }
    h1 { font-weight: 700; }
    .subtitle { color: #6b6b6b; font-size: 1.05rem; margin-top: -0.6rem; margin-bottom: 1.8rem; }
    .stForm { border: 1px solid #e6e6e6; border-radius: 14px; padding: 1.8rem; background: #fafafa; }
    div[data-testid="stFormSubmitButton"] button {
        width: 100%; border-radius: 8px; padding: 0.6rem 0; font-weight: 600;
    }
    .result-card {
        border: 1px solid #e6e6e6; border-radius: 14px; padding: 1.8rem;
        background: white; margin-top: 1.2rem;
    }
    .footer-note { color: #9a9a9a; font-size: 0.85rem; text-align: center; margin-top: 2rem; }
</style>
""", unsafe_allow_html=True)

st.markdown("# 📝 Job Application Assistant")
st.markdown('<p class="subtitle">Researches the company, tailors your resume, '
            'and drafts a cover letter — powered by CrewAI + Groq.</p>',
            unsafe_allow_html=True)

with st.form("job_app_form"):
    col1, col2 = st.columns(2)
    with col1:
        company_name = st.text_input("Company name", placeholder="Anthropic")
    with col2:
        job_title = st.text_input("Job title", placeholder="Software Engineer")

    candidate_name = st.text_input("Your name", placeholder="Jordan Lee")

    job_description = st.text_area(
        "Job description",
        placeholder="Paste the full job posting here...",
        height=180,
    )

    st.markdown("**Your resume**")
    resume_file = st.file_uploader(
        "Upload a PDF or DOCX (or skip this and paste text below)",
        type=["pdf", "docx"],
    )
    resume_pasted = st.text_area(
        "...or paste resume text here",
        placeholder="Paste your resume text here if you didn't upload a file",
        height=150,
    )

    submitted = st.form_submit_button("Generate cover letter")

if submitted:
    resume_text = ""
    if resume_file is not None:
        try:
            resume_text = extract_text(resume_file)
        except Exception as e:
            st.error(f"Couldn't read that file: {e}")
    elif resume_pasted.strip():
        resume_text = resume_pasted.strip()

    missing = [
        name for name, val in [
            ("company name", company_name), ("job title", job_title),
            ("your name", candidate_name), ("job description", job_description),
            ("resume", resume_text),
        ] if not val
    ]

    if missing:
        st.error(f"Missing: {', '.join(missing)}. Please fill in every field "
                 f"(or upload/paste a resume) before submitting.")
    else:
        with st.spinner("Running the crew — researching, tailoring, writing… "
                         "this can take 30–90 seconds."):
            try:
                result = run(
                    company_name=company_name,
                    job_title=job_title,
                    job_description=job_description,
                    candidate_name=candidate_name,
                    resume_text=resume_text,
                )
                st.markdown('<div class="result-card">', unsafe_allow_html=True)
                st.markdown("### Your cover letter")
                st.markdown(str(result))
                st.markdown('</div>', unsafe_allow_html=True)

                st.download_button(
                    "Download as .md",
                    data=str(result),
                    file_name="cover_letter.md",
                    mime="text/markdown",
                )
            except Exception as e:
                st.error(f"Something went wrong: {e}")

st.markdown('<p class="footer-note">Your API keys are read from environment '
            'variables / Streamlit secrets — never entered in this UI.</p>',
            unsafe_allow_html=True)