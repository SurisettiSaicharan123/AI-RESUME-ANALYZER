import streamlit as st
from parser import extract_text
from skills import find_skills
from ats import calculate_score
from ai_suggestions import get_suggestions

st.title("AI Resume Analyzer")

job_description = st.text_area("Paste Job Description Here")

uploaded_file = st.file_uploader("Upload Resume", type="pdf")

if uploaded_file is not None:

    text = extract_text(uploaded_file)

    st.subheader("Extracted Resume Text")
    st.write(text)

    skills = find_skills(text)

    st.subheader("Skills Detected")
    st.write(skills)

    score = calculate_score(skills)

    st.subheader("ATS SCORE")
    st.write(f"{score}%")

    st.progress(score)

    if job_description:

        job_skills = find_skills(job_description)

        missing_skills = []

        for skill in job_skills:
            if skill not in skills:
                missing_skills.append(skill)

        st.subheader("Missing Skills")
        st.write(missing_skills)

        suggestions = get_suggestions(
            text,
            missing_skills
        )

        st.subheader("AI Suggestions")
        st.write(suggestions)
