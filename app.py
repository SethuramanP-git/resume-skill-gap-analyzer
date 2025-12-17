import streamlit as st
from analyzer import analyze_resume_jd

st.set_page_config(page_title="Resume Skill Gap Analyzer")

st.title("Resume Skill Gap Analyzer")

resume_text = st.text_area("Paste Resume Text", height=200)
jd_text = st.text_area("Paste Job Description Text", height=200)

if st.button("Analyze"):
    if resume_text.strip() == "" or jd_text.strip() == "":
        st.warning("Please paste both Resume and Job Description.")
    else:
        result = analyze_resume_jd(resume_text, jd_text)

        st.subheader("Analysis Result")
        st.write("Resume Skills:", result["resume_skills"])
        st.write("JD Skills:", result["jd_skills"])
        st.write("Matched Skills:", result["matched_skills"])
        st.write("Missing Skills:", result["missing_skills"])
        st.success(f"Match Percentage: {result['match_percentage']} %")
