import streamlit as st
from generator import generate_questions

st.title("🧠 AI Interview Question Generator")

profile = st.text_area("Enter Intern Profile")
job_desc = st.text_area("Enter Job Description")

if st.button("Generate Questions"):
    result = generate_questions(profile, job_desc)

    st.subheader("💻 Technical Questions")
    for q in result["technical"]:
        st.write("•", q)

    st.subheader("🧑 Behavioral Questions")
    for q in result["behavioral"]:
        st.write("•", q)

    st.subheader("📊 Skill Gap Analysis")
    for q in result["skill_gap"]:
        st.write("•", q)