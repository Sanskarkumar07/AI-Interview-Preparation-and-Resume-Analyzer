import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Interview Prep Platform", layout="wide")

st.title("🤖 AI Interview Preparation & Resume Analyzer")
st.markdown("Built for IBM AI Internship 🚀")

# Upload Resume
uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

# Job Description Input
job_description = st.text_area("Paste Job Description Here")

if uploaded_file is not None:

    # ===== ATS SCORE SECTION =====
    if st.button("Analyze ATS Score"):
        with st.spinner("Calculating ATS Score..."):
            files = {"file": uploaded_file}
            data = {"job_description": job_description}

            response = requests.post(
                f"{BACKEND_URL}/ats-score/",
                files=files,
                data=data
            )

            result = response.json()

            st.subheader("📊 ATS Score")
            st.metric("Match Percentage", f"{result['ats_score_percent']}%")

            st.subheader("❌ Missing Keywords")
            st.write(result["missing_keywords"])

    # ===== INTERVIEW QUESTIONS SECTION =====
    if st.button("Generate Interview Questions"):
        with st.spinner("Generating Questions..."):
            files = {"file": uploaded_file}

            response = requests.post(
                f"{BACKEND_URL}/generate-questions/",
                files=files
            )

            result = response.json()

            st.subheader("🧠 Detected Skills")
            st.write(result["detected_skills"])

            st.subheader("💻 Technical Questions")
            for q in result["interview_questions"]["technical_questions"]:
                st.write("- ", q)

            st.subheader("👔 HR Questions")
            for q in result["interview_questions"]["hr_questions"]:
                st.write("- ", q)

            st.subheader("🤝 Behavioral Questions")
            for q in result["interview_questions"]["behavioral_questions"]:
                st.write("- ", q)

                st.subheader("🎤 Mock Interview Answer Evaluation")

question_input = st.text_input("Enter Interview Question")
answer_input = st.text_area("Type Your Answer")

if st.button("Evaluate My Answer"):
    response = requests.post(
        f"{BACKEND_URL}/evaluate-answer/",
        json={
            "question": question_input,
            "user_answer": answer_input
        }
    )

    result = response.json()

    st.metric("Answer Score", f"{result['score']}%")
    st.write("Feedback:", result["feedback"])

